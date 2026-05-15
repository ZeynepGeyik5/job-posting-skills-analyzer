import sqlite3
import pandas as pd
import os
import re

# Create output folder
os.makedirs("data", exist_ok=True)

db_path = "database/jobs.db"
sql_file_path = "sql/analysis_queries.sql"

# Read SQL file
with open(sql_file_path, "r", encoding="utf-8") as file:
    sql_content = file.read()

# Split queries by "-- name: query_name"
parts = re.split(r"--\s*name:\s*(\w+)", sql_content)

queries = {}

for i in range(1, len(parts), 2):
    query_name = parts[i].strip()
    query_sql = parts[i + 1].strip()

    if query_sql:
        queries[query_name] = query_sql

# Connect to SQLite database
conn = sqlite3.connect(db_path)

# Execute each query and save result as CSV
for name, query in queries.items():
    df = pd.read_sql_query(query, conn)

    print(f"\n{name}")
    print(df)

    output_path = f"data/{name}.csv"
    df.to_csv(output_path, index=False)

conn.close()

print("\nAnalysis step completed successfully.")