import pandas as pd
import sqlite3
import os

# Create database folder if it does not exist
os.makedirs("database", exist_ok=True)

# File paths
jobs_csv_path = "data/jobs_cleaned.csv"
skills_csv_path = "data/job_skills.csv"
db_path = "database/jobs.db"

# Read transformed CSV files
jobs_df = pd.read_csv(jobs_csv_path)
job_skills_df = pd.read_csv(skills_csv_path)

# Connect to SQLite database
conn = sqlite3.connect(db_path)

# Load data into SQLite tables
jobs_df.to_sql("jobs", conn, if_exists="replace", index=False)
job_skills_df.to_sql("job_skills", conn, if_exists="replace", index=False)

# Check loaded tables
jobs_count = pd.read_sql_query("SELECT COUNT(*) AS total_jobs FROM jobs", conn)
skills_count = pd.read_sql_query("SELECT COUNT(*) AS total_skills FROM job_skills", conn)

print("Load step completed successfully.")
print(jobs_count)
print(skills_count)

# Close connection
conn.close()