import os
import asyncio
import json
import threading
import anthropic

from client.memory import ConversationMemory
from mcp import ClientSession
from mcp.client.sse import sse_client


class ClaudeMCPClient:
    def __init__(self):
        self.session = None
        self.memory = ConversationMemory()
        self.connected = False
        self.available_tools = []

        self._sse_cm = None
        self._read = None
        self._write = None

        # Each instance gets its own event loop running in a background thread
        self._loop = asyncio.new_event_loop()
        self._thread = threading.Thread(target=self._run_loop, daemon=True)
        self._thread.start()

        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise ValueError("ANTHROPIC_API_KEY not found. Please add it to your .env file.")

        self.client = anthropic.Anthropic(api_key=api_key)

    def _run_loop(self):
        """Run the event loop in a background thread."""
        self._loop.run_forever()

    def _run_async(self, coro):
        """Submit a coroutine to the background event loop and wait for result."""
        future = asyncio.run_coroutine_threadsafe(coro, self._loop)
        return future.result(timeout=60)

    async def _connect(self):
        print("🔌 Opening SSE connection...")
        self._sse_cm = sse_client("http://127.0.0.1:8000/sse")
        self._read, self._write = await self._sse_cm.__aenter__()

        print("📡 Transport connected")
        self.session = ClientSession(self._read, self._write)

        print("📡 Initializing MCP session...")
        await self.session.initialize()

        response = await self.session.list_tools()
        self.available_tools = [
            {
                "name": tool.name,
                "description": tool.description,
                "input_schema": tool.inputSchema,
            }
            for tool in response.tools
        ]

        print(f"✅ Connected! Tools: {[t['name'] for t in self.available_tools]}")
        self.connected = True

    def connect(self):
        """Sync connect — safe to call from Streamlit."""
        self._run_async(self._connect())

    async def _call_tool(self, name, args):
        print(f"🔧 Calling tool: {name}")
        result = await self.session.call_tool(name, args)
        try:
            return result.content[0].text
        except Exception:
            return str(result)

    async def _process_query(self, user_query: str) -> str:
        self.memory.add("user", user_query)

        messages = [{"role": "user", "content": user_query}]

        system_prompt = """You are a Telecom AI Agent specializing in customer churn analysis.
You have access to MCP tools to fetch customer data, predict churn probability, and explain churn factors.
When given a customer ID (format: NNNN-XXXXX), use the tools to:
1. Fetch their data with get_customer_data_tool
2. Predict their churn risk with predict_churn_tool
3. Explain the top factors with explain_churn_tool
Then provide a clear, friendly summary for the support agent with risk level, key factors, and retention recommendations.
If no customer ID is provided, use 7590-VHVEG as the default."""

        response = self.client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=2000,
            system=system_prompt,
            tools=self.available_tools,
            messages=messages,
        )

        while response.stop_reason == "tool_use":
            messages.append({"role": "assistant", "content": response.content})

            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    tool_name = block.name
                    tool_args = block.input
                    print(f"\n[Claude requested: {tool_name}]")

                    try:
                        raw_result = await self._call_tool(tool_name, tool_args)
                        try:
                            parsed = json.loads(raw_result)
                            result_content = json.dumps(parsed)
                        except Exception:
                            result_content = raw_result
                    except Exception as e:
                        result_content = f"Error calling tool: {str(e)}"

                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result_content,
                    })

            messages.append({"role": "user", "content": tool_results})

            response = self.client.messages.create(
                model="claude-sonnet-4-20250514",
                max_tokens=2000,
                system=system_prompt,
                tools=self.available_tools,
                messages=messages,
            )

        final_text = []
        for block in response.content:
            if hasattr(block, "text"):
                final_text.append(block.text)

        result = "\n".join(final_text)
        self.memory.add("assistant", result)
        return result

    def run_query_sync(self, query: str) -> str:
        """Sync query — safe to call from Streamlit."""
        return self._run_async(self._process_query(query))
