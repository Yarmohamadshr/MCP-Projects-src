from mcp.server.fastmcp import FastMCP
import asyncio

from app.tools.customer_tool import get_customer_data
from app.tools.churn_tool import predict_churn
from app.tools.explain_tool import explain_churn

mcp = FastMCP("telecom-intelligence-agent-v2")


@mcp.tool()
def get_customer_data_tool(customer_id: str) -> dict:
    return get_customer_data(customer_id)


@mcp.tool()
def predict_churn_tool(features: dict) -> dict:
    return predict_churn(features)


@mcp.tool()
def explain_churn_tool(features: dict, churn_probability: float) -> dict:
    return explain_churn(features, churn_probability)


async def main():
    await mcp.run_sse_async()   # ✅ NO host/port


if __name__ == "__main__":
    asyncio.run(main())