# Job Posting Skills Analyzer

## Project Overview

Job Posting Skills Analyzer is a beginner-friendly data analysis project that uses real-world job posting data to identify the most demanded technical skills for different data-related roles.

The project follows a simple ETL flow:

Extract → Transform → Load → Analyze → Visualize

It extracts job posting data, cleans and transforms it with Python and Pandas, loads the structured data into a SQLite database, runs SQL-based analysis, and visualizes the results using a Streamlit dashboard.

---

## Dataset

This project uses the `lukebarousse/data_jobs` dataset from Hugging Face.

The dataset contains real-world job posting data, including job titles, company names, locations, remote work information, posting dates, and required skills.

For this beginner version, the first 10,000 rows were used to keep the project lightweight and easy to run locally.

---

## Technologies Used

- Python
- Pandas
- SQLite
- SQL
- Streamlit
- Matplotlib
- Hugging Face Datasets

---

## Project Structure

```text
job-posting-skills-analyzer/
│
├── data/
│   ├── jobs_sample.csv
│   ├── jobs_cleaned.csv
│   ├── job_skills.csv
│   └── analysis result CSV files
│
├── database/
│   └── jobs.db
│
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── analysis.py
│
├── sql/
│   └── analysis_queries.sql
│
├── dashboard/
│   └── app.py
│
├── screenshots/
│   └── dashboard_preview.png
│
├── requirements.txt
├── .gitignore
└── README.md