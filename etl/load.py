import pandas as pd
import sqlite3

df = pd.read_csv("data/cleaned_churn_data.csv")

conn = sqlite3.connect("churn_analytics.db")

df.to_sql("cleaned_churn_data", conn, if_exists="replace", index=False)

conn.close()

print("Cleaned data loaded successfully into SQLite database!")
print("Database created: churn_analytics.db")
print("Table created: cleaned_churn_data")