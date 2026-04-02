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

        self._loop = None
        self._thread = None
        self._ready = threading.Event()

        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise ValueError("ANTHROPIC_API_KEY not found.")
        self.client = anthropic.Anthropic(api_key=api_key)

        # Start background thread with its own event loop
        self._thread = threading.Thread(target=self._start_loop, daemon=True)
        self._thread.start()
        self._ready.wait()  # Wait until loop is running

    def _start_loop(self):
        self._loop = asyncio.new_event_loop()
        asyncio.set_event_loop(self._loop)
        self._ready.set()
        self._loop.run_forever()

    def _run(self, coro, timeout=30):
        """Run coroutine in background loop and return result."""
        future = asyncio.run_coroutine_threadsafe(coro, self._loop)
        return future.result(timeout=timeout)

    def connect(self):
        self._run(self._connect(), timeout=30)

    async def _connect(self):
        print("🔌 Opening SSE connection...")

        # Use context manager properly within the background loop
        self._exit_stack = asyncio.get_event_loop()
        
        from contextlib import AsyncExitStack
        self._stack = AsyncExitStack()
        
        sse = sse_client("http://127.0.0.1:8000/sse")
        self._read, self._write = await self._stack.enter_async_context(sse)
        print("📡 Transport connected")

        self.session = await self._stack.enter_async_context(
            ClientSession(self._read, self._write)
        )
        print("📡 Initializing MCP session...")
        await self.session.initialize()

        response = await self.session.list_tools()
        self.available_tools = [
            {
                "name": t.name,
                "description": t.description,
                "input_schema": t.inputSchema,
            }
            for t in response.tools
        ]

        print(f"✅ Connected! Tools: {[t['name'] for t in self.available_tools]}")
        self.connected = True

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
When given a customer ID (format: NNNN-XXXXX), use the tools to:
1. Fetch their data with get_customer_data_tool
2. Predict their churn risk with predict_churn_tool
3. Explain the top factors with explain_churn_tool
Then provide a clear, friendly summary with risk level, key factors, and retention recommendations.
If no customer ID is provided, use 7590-VHVEG as the default.
Never include XML tags or raw tool syntax in your response."""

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
                    print(f"\n[Claude requested: {block.name}]")
                    try:
                        raw = await self._call_tool(block.name, block.input)
                        try:
                            content = json.dumps(json.loads(raw))
                        except Exception:
                            content = raw
                    except Exception as e:
                        content = f"Error: {str(e)}"

                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": content,
                    })

            messages.append({"role": "user", "content": tool_results})
            response = self.client.messages.create(
                model="claude-sonnet-4-20250514",
                max_tokens=2000,
                system=system_prompt,
                tools=self.available_tools,
                messages=messages,
            )

        result = "\n".join(
            block.text for block in response.content if hasattr(block, "text")
        )
        self.memory.add("assistant", result)
        return result

    def run_query_sync(self, query: str) -> str:
        return self._run(self._process_query(query), timeout=120)
