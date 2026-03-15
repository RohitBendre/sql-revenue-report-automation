import mysql.connector
import pandas as pd

# Step 1 — Connect to MySQL
connection = mysql.connector.connect(
    host="localhost",
    user="pyuser",
    password="py12345",
    database="chinook",
    auth_plugin="mysql_native_password"
)

# Step 2 — Read SQL query from file
with open("query.sql", "r") as file:
    query = file.read()

# Step 3 — Execute query
df = pd.read_sql(query, connection)

# Step 4 — Export to Excel
df.to_excel("monthly_revenue_report.xlsx", index=False)

print("Report generated successfully!")