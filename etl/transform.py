import pandas as pd

df = pd.read_csv("data/WA_Fn-UseC_-Telco-Customer-Churn.csv")

# Convert TotalCharges to number
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")

# Fill missing TotalCharges
df["TotalCharges"] = df["TotalCharges"].fillna(0)

# Create churn flag
df["Churn_Flag"] = df["Churn"].map({"Yes": 1, "No": 0})

# Create customer lifetime value
df["Customer_Lifetime_Value"] = df["MonthlyCharges"] * df["tenure"]

# Create risk level
def risk_level(row):
    if row["Contract"] == "Month-to-month" and row["tenure"] < 12 and row["MonthlyCharges"] > 70:
        return "High Risk"
    elif row["Contract"] == "Month-to-month":
        return "Medium Risk"
    else:
        return "Low Risk"

df["Risk_Level"] = df.apply(risk_level, axis=1)

# Save cleaned file
df.to_csv("data/cleaned_churn_data.csv", index=False)

print("Data cleaned successfully!")
print(df.head())
print("Cleaned file saved as data/cleaned_churn_data.csv")