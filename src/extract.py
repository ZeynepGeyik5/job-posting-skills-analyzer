from datasets import load_dataset
import pandas as pd
import os

# Create data folder if it does not exist
os.makedirs("data", exist_ok=True)

# Load real job posting dataset from Hugging Face
dataset = load_dataset("lukebarousse/data_jobs")

# Get the first available split
split_name = list(dataset.keys())[0]
df = dataset[split_name].to_pandas()

print("Dataset loaded successfully.")
print("Shape:", df.shape)
print("Columns:")
print(df.columns)

# Use first 10,000 rows for beginner-friendly project size
df = df.head(10000)

# Select useful columns
selected_columns = [
    "job_title_short",
    "job_title",
    "company_name",
    "job_country",
    "job_location",
    "job_work_from_home",
    "job_posted_date",
    "job_skills"
]

df = df[selected_columns]

# Save sample data
df.to_csv("data/jobs_sample.csv", index=False)

print("Sample data saved to data/jobs_sample.csv")
print(df.head())