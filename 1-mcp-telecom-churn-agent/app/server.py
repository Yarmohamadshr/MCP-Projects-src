from mcp.server.fastmcp import FastMCP

from app.tools.customer_tool import get_customer_data
from app.tools.churn_tool import predict_churn
from app.tools.explain_tool import explain_churn
from app.tools.recommendation_tool import recommend_action

mcp = FastMCP("telecom-churn-agent")


@mcp.tool()
def get_customer_data_tool(customer_id: str) -> dict:
    """
    Fetch customer data for a given telecom customer ID.
    """
    return get_customer_data(customer_id)


@mcp.tool()
def predict_churn_tool(features: dict) -> dict:
    """
    Predict customer churn probability from feature values.
    """
    return predict_churn(features)


@mcp.tool()
def explain_churn_tool(features: dict, churn_probability: float) -> dict:
    """
    Explain likely drivers of churn using simple business rules.
    """
    return explain_churn(features, churn_probability)


@mcp.tool()
def recommend_action_tool(features: dict, churn_result: dict, explanation: dict) -> dict:
    """
    Recommend a customer retention action based on risk and profile.
    """
    return recommend_action(features, churn_result, explanation)


if __name__ == "__main__":
    mcp.run()