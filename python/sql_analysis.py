import sqlite3
import pandas as pd

conn = sqlite3.connect("churn_analytics.db")

query = """
SELECT
COUNT(*) AS total_customers
FROM cleaned_churn_data
"""

result = pd.read_sql(query, conn)

print(result)

conn.close()