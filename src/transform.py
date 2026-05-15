import pandas as pd
import ast
import os

# Create output folder if it does not exist
os.makedirs("data", exist_ok=True)

# Read extracted job data
df = pd.read_csv("data/jobs_sample.csv")

# Add job_id column
df.insert(0, "job_id", range(1, len(df) + 1))

# Clean date column
df["job_posted_date"] = pd.to_datetime(df["job_posted_date"], errors="coerce")

# Create jobs table
jobs_df = df[
    [
        "job_id",
        "job_title_short",
        "job_title",
        "company_name",
        "job_country",
        "job_location",
        "job_work_from_home",
        "job_posted_date",
    ]
]

# Create job_skills table
skills_rows = []

for _, row in df.iterrows():
    job_id = row["job_id"]
    job_title_short = row["job_title_short"]
    skills = row["job_skills"]

    if pd.isna(skills):
        continue

    try:
        skills_list = ast.literal_eval(skills)
    except:
        continue

    if isinstance(skills_list, list):
        for skill in skills_list:
            skills_rows.append(
                {
                    "job_id": job_id,
                    "job_title_short": job_title_short,
                    "skill": skill.lower().strip(),
                }
            )

job_skills_df = pd.DataFrame(skills_rows)

# Save transformed data
jobs_df.to_csv("data/jobs_cleaned.csv", index=False)
job_skills_df.to_csv("data/job_skills.csv", index=False)

print("Transform step completed successfully.")
print("jobs_cleaned.csv shape:", jobs_df.shape)
print("job_skills.csv shape:", job_skills_df.shape)
print(job_skills_df.head())