import pandas as pd
import ast
from collections import Counter

def extract_skills(df):
    skills_list = []

    for skills in df["job_skills"]:
        if pd.isna(skills) or skills == "":
            continue

        try:
            skills = ast.literal_eval(skills)

            for skill in skills:
                skills_list.append(skill.strip().lower())

        except(ValueError, SyntaxError):
            continue

    return skills_list

def get_skill_counts(df):
    skill_list = extract_skills(df)

    skill_count = Counter(skill_list)

    result = pd.DataFrame(skill_count.items(), columns=["skill", "count"])

    result = result.sort_values(by="count", ascending=False)

    return result.reset_index(drop=True)

def get_top_skills(df, top_n=20):
    skill_counts = get_skill_counts(df)

    return skill_counts.head(top_n)


def get_total_unique_skills(df):
    skills_list = extract_skills(df)

    return len(set(skills_list))