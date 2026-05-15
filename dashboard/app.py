import streamlit as st
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
from pathlib import Path

# Project root path
BASE_DIR = Path(__file__).resolve().parents[1]
DB_PATH = BASE_DIR / "database" / "jobs.db"

st.set_page_config(
    page_title="Job Posting Skills Analyzer",
    layout="wide"
)

st.title("Job Posting Skills Analyzer")

st.write(
    "This dashboard analyzes real-world job posting data to identify the most demanded technical skills by role."
)

# Connect to SQLite database
conn = sqlite3.connect(DB_PATH)

# Load available job roles
roles_query = """
SELECT DISTINCT job_title_short
FROM jobs
WHERE job_title_short IS NOT NULL
ORDER BY job_title_short;
"""

roles_df = pd.read_sql_query(roles_query, conn)
roles = roles_df["job_title_short"].tolist()

# Sidebar role selection
st.sidebar.header("Filters")
selected_role = st.sidebar.selectbox("Select a job role", roles)

# Main metrics
total_jobs_query = """
SELECT COUNT(*) AS total_jobs
FROM jobs;
"""

total_skills_query = """
SELECT COUNT(*) AS total_skills
FROM job_skills;
"""

total_jobs = pd.read_sql_query(total_jobs_query, conn)["total_jobs"][0]
total_skills = pd.read_sql_query(total_skills_query, conn)["total_skills"][0]

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Job Postings", total_jobs)

with col2:
    st.metric("Total Skill Mentions", total_skills)

st.divider()

# Top skills for selected role
st.subheader(f"Top 10 Skills for {selected_role}")

top_skills_query = """
SELECT 
    skill,
    COUNT(*) AS demand_count
FROM job_skills
WHERE job_title_short = ?
GROUP BY skill
ORDER BY demand_count DESC
LIMIT 10;
"""

top_skills_df = pd.read_sql_query(
    top_skills_query,
    conn,
    params=(selected_role,)
)

col_table, col_chart = st.columns(2)

with col_table:
    st.dataframe(top_skills_df, width="stretch")

with col_chart:
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.barh(top_skills_df["skill"], top_skills_df["demand_count"])
    ax.set_xlabel("Demand Count")
    ax.set_ylabel("Skill")
    ax.set_title(f"Top 10 Skills for {selected_role}")
    ax.invert_yaxis()
    plt.tight_layout()

    st.pyplot(fig)

st.divider()

# Remote job ratio by role
st.subheader("Remote Job Ratio by Role")

remote_query = """
SELECT 
    job_title_short,
    ROUND(
        AVG(CASE WHEN job_work_from_home = 1 THEN 1 ELSE 0 END) * 100, 
        2
    ) AS remote_ratio_percentage
FROM jobs
GROUP BY job_title_short
ORDER BY remote_ratio_percentage DESC;
"""

remote_df = pd.read_sql_query(remote_query, conn)

col_remote_table, col_remote_chart = st.columns(2)

with col_remote_table:
    st.dataframe(remote_df, width="stretch")

with col_remote_chart:
    fig2, ax2 = plt.subplots(figsize=(6, 4))
    ax2.barh(remote_df["job_title_short"], remote_df["remote_ratio_percentage"])
    ax2.set_xlabel("Remote Ratio (%)")
    ax2.set_ylabel("Job Role")
    ax2.set_title("Remote Job Ratio by Role")
    ax2.invert_yaxis()
    plt.tight_layout()

    st.pyplot(fig2)

st.divider()

# Job count by role
st.subheader("Number of Job Postings by Role")

job_count_query = """
SELECT 
    job_title_short,
    COUNT(*) AS job_count
FROM jobs
GROUP BY job_title_short
ORDER BY job_count DESC;
"""

job_count_df = pd.read_sql_query(job_count_query, conn)

col_job_table, col_job_chart = st.columns(2)

with col_job_table:
    st.dataframe(job_count_df, width="stretch")

with col_job_chart:
    fig3, ax3 = plt.subplots(figsize=(6, 4))
    ax3.barh(job_count_df["job_title_short"], job_count_df["job_count"])
    ax3.set_xlabel("Job Count")
    ax3.set_ylabel("Job Role")
    ax3.set_title("Number of Job Postings by Role")
    ax3.invert_yaxis()
    plt.tight_layout()

    st.pyplot(fig3)

# Close database connection
conn.close()