import pandas as pd

df = pd.read_csv("data/cleaned_churn_data.csv")

print("\n========== CUSTOMER CHURN ANALYSIS ==========\n")

total_customers = len(df)

churned_customers = len(df[df["Churn"] == "Yes"])

churn_rate = round((churned_customers / total_customers) * 100, 2)

total_revenue = round(df["MonthlyCharges"].sum(), 2)

revenue_lost = round(
    df[df["Churn"] == "Yes"]["MonthlyCharges"].sum(), 2
)

print(f"Total Customers: {total_customers}")
print(f"Churned Customers: {churned_customers}")
print(f"Churn Rate: {churn_rate}%")
print(f"Total Monthly Revenue: ${total_revenue}")
print(f"Revenue Lost To Churn: ${revenue_lost}")

print("\nTop 5 Contract Types by Churn:\n")

print(
    df[df["Churn"] == "Yes"]
    .groupby("Contract")
    .size()
    .sort_values(ascending=False)
)