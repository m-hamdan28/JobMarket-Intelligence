import pandas as pd

def get_average_salary(df): # average yearly salary.
    avg = df["salary_year_avg"].mean()
    return avg

def get_salary_by_country(df): # country-wise average salary.
    salary_data = df.dropna(subset=["salary_year_avg"])
    result = salary_data.groupby("job_country")["salary_year_avg"].mean()
    result = result.sort_values(acending=False)

    return result.reset_index()

def get_salary_by_job_title(df): # job-title-wise average salary.
    salary_data = df.dropna(subset="salary_year_avg")
    result = salary_data.groupby("job_title")["salary_year_avg"].mean()
    result = result.sort_values(acending=False)

    return result.reset_index()

def get_top_paying_jobs(df, top_n=10): # highest-paying job titles.
    salary_data = get_salary_by_job_title(df)

    return salary_data.head(top_n)

