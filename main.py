from src.data_loader import load_data
from src.data_cleaning import (
    clean_data,
    handle_missing_values,
    clean_column_names,
    convert_data_types,
    clean_skills_data,
    save_cleaned_data
)

from src.skills_analysis import get_top_skills
from src.salary_analysis import get_average_salary, get_top_paying_jobs
from src.job_analysis import get_top_job_titles, get_jobs_by_country
from src.visualizations import (
    plot_top_skills,
    plot_top_job_titles,
    plot_salary_by_job,
    plot_jobs_by_country
)

def main():
    df = load_data("data/raw/data_jobs.csv")

    df_clean = clean_data(df)
    df_clean = handle_missing_values(df_clean)
    df_clean = clean_column_names(df_clean)
    df_clean = convert_data_types(df_clean)
    df_clean = clean_skills_data(df_clean)

    save_cleaned_data(df_clean, "data/processed/cleaned_jobs.csv")

    print("Average Yearly Salary:", get_average_salary(df_clean))

    top_skills = get_top_skills(df_clean, 15)
    top_jobs = get_top_job_titles(df_clean, 10)
    top_countries = get_jobs_by_country(df_clean, 10)
    top_paying_jobs = get_top_paying_jobs(df_clean, 10)

    print("\nTop Skills:")
    print(top_skills)

    print("\nTop Job Titles:")
    print(top_jobs)

    print("\nTop Countries:")
    print(top_countries)

    print("\nTop Paying Jobs:")
    print(top_paying_jobs)

    plot_top_skills(top_skills)
    plot_top_job_titles(top_jobs)
    plot_salary_by_job(top_paying_jobs)
    plot_jobs_by_country(top_countries)


if __name__ == "__main__":
    main()