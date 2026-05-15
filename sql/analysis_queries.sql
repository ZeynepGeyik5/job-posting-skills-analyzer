-- name: top_10_skills
SELECT 
    skill,
    COUNT(*) AS demand_count
FROM job_skills
GROUP BY skill
ORDER BY demand_count DESC
LIMIT 10;


-- name: top_skills_data_engineer
SELECT 
    skill,
    COUNT(*) AS demand_count
FROM job_skills
WHERE job_title_short = 'Data Engineer'
GROUP BY skill
ORDER BY demand_count DESC
LIMIT 10;


-- name: top_skills_data_analyst
SELECT 
    skill,
    COUNT(*) AS demand_count
FROM job_skills
WHERE job_title_short = 'Data Analyst'
GROUP BY skill
ORDER BY demand_count DESC
LIMIT 10;


-- name: top_skills_data_scientist
SELECT 
    skill,
    COUNT(*) AS demand_count
FROM job_skills
WHERE job_title_short = 'Data Scientist'
GROUP BY skill
ORDER BY demand_count DESC
LIMIT 10;


-- name: remote_ratio_by_role
SELECT 
    job_title_short,
    ROUND(
        AVG(CASE WHEN job_work_from_home = 1 THEN 1 ELSE 0 END) * 100, 
        2
    ) AS remote_ratio_percentage
FROM jobs
GROUP BY job_title_short
ORDER BY remote_ratio_percentage DESC;


-- name: job_count_by_role
SELECT 
    job_title_short,
    COUNT(*) AS job_count
FROM jobs
GROUP BY job_title_short
ORDER BY job_count DESC;