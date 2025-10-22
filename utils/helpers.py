def categorize_role(title):
    title = title.lower()
    if "python" in title:
        return "Python Developer"
    elif "data scientist" in title or "data science" in title:
        return "Data Scientist"
    elif "machine learning" in title or "ml" in title:
        return "ML/AI Developer"
    elif "gen ai" in title or "generative ai" in title:
        return "Gen AI Developer"
    else:
        return "Other"

def filter_jobs(jobs, selected_company, selected_location, selected_experience, selected_role):
    filtered = [
        job for job in jobs
        if (selected_company == "All" or job["company"] == selected_company)
        and (selected_location == "All" or job["location"] == selected_location)
        and (selected_experience == "All" or job["experience"] == selected_experience)
        and (selected_role == "All" or categorize_role(job["title"]) == selected_role)
    ]
    return filtered
