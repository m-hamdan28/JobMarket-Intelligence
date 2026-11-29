
def get_top_job_titles(df, top_n=10):
    result = df["job_title"].value_counts().head(top_n)
    return result.reset_index()


def get_jobs_by_country(df, top_n=10):
    result = df["job_country"].value_counts().head(top_n)
    return result.reset_index()


def get_jobs_by_schedule(df):
    result = df["job_schedule_type"].value_counts()
    return result.reset_index()


def get_top_companies(df, top_n=10):
    result = df["company_name"].value_counts().head(top_n)
    return result.reset_index()


def get_jobs_by_location(df, top_n=10):
    result = df["job_location"].value_counts().head(top_n)
    return result.reset_index()
