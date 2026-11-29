import matplotlib.pyplot as plt 

def plot_top_skills(skill_data):
    plt.figure(figsize=(12,6))
    plt.bar(skill_data["skill"], skill_data["count"])
    plt.xticks(rotation=45, ha="right")
    plt.title("Top Demanded Skills")
    plt.xlabel("Skills")
    plt.ylabel("Number of Job Postings")
    plt.tight_layout()
    plt.show()

def plot_top_job_titles(job_data):
    plt.figure(figsize=(12,6))
    plt.bar(job_data["job_title"], job_data["count"])
    plt.xticks(rotation=45, ha="right")
    plt.title("Top Job Titles")
    plt.xlabel("Job Titles")
    plt.ylabel("Number of Jobs")
    plt.tight_layout()
    plt.show()

def plot_salary_by_job(salary_data):
    plt.figure(figsize=(12, 6))
    plt.barh(salary_data["job_title"], salary_data["salary_year_avg"])
    plt.xlabel("Average Yearly Salary")
    plt.ylabel("Job Title")
    plt.title("Top Paying Jobs")
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.show()

def plot_jobs_by_country(country_data):
    plt.figure(figsize=(12, 6))
    plt.bar(country_data["job_country"], country_data["count"])
    plt.xticks(rotation=45, ha="right")
    plt.title("Job Demand by Country")
    plt.xlabel("Country")
    plt.ylabel("Number of Jobs")
    plt.tight_layout()
    plt.show()
