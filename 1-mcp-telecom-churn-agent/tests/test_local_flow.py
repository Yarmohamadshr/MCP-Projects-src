from app.tools.customer_tool import get_customer_data
from app.tools.churn_tool import predict_churn
from app.tools.explain_tool import explain_churn
from app.tools.recommendation_tool import recommend_action

customer_id = "7590-VHVEG"  # example ID from common copies of the dataset

customer = get_customer_data(customer_id)
features = customer["features"]

prediction = predict_churn(features)
explanation = explain_churn(features, prediction["churn_probability"])
recommendation = recommend_action(features, prediction, explanation)

print("CUSTOMER:", customer)
print("PREDICTION:", prediction)
print("EXPLANATION:", explanation)
print("RECOMMENDATION:", recommendation)