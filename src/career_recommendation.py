import pandas as pd
import ast

def recommend_jobs(df, user_skills, top_n=10):
    user_skills = [skill.lower().strip() for skill in user_skills]

    recommendations = []

    for index, row in df.iterrows():
        job_skills = row["job_skills"]

        if pd.isna(job_skills) or job_skills == "":
            continue

        try:
            job_skills = ast.literal_eval(job_skills)
        except (ValueError, SyntaxError):
            continue

        job_skills = [skill.lower().strip() for skill in job_skills]

        matched_skills = []

        for skill in user_skills:
            if skill in job_skills:
                matched_skills.append(skill)

        if len(matched_skills) > 0:
            recommendations.append({
                "job_title": row["job_title"],
                "company_name": row["company_name"],
                "job_country": row["job_country"],
                "matched_skills": matched_skills,
                "match_count": len(matched_skills)
            })

    result = pd.DataFrame(recommendations)

    if result.empty:
        return result

    result = result.sort_values(
        by="match_count",
        ascending=False
    )

    return result.head(top_n).reset_index(drop=True)
