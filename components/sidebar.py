import streamlit as st

def categorize_role(title):
    """Categorize job titles into broader roles"""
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

def render_sidebar(jobs):
    # Company dropdown
    companies = sorted(list({job["company"] for job in jobs}))
    companies.insert(0, "All")
    selected_company = st.sidebar.selectbox("Company", companies)

    # Location dropdown
    locations = sorted(list({job["location"] for job in jobs}))
    locations.insert(0, "All")
    selected_location = st.sidebar.selectbox("Location", locations)

    # Experience dropdown
    experiences = ["All", "Fresher", "1 Year", "2 Years", "3 Years", "4 Years", "5+ Years"]
    selected_experience = st.sidebar.selectbox("Experience", experiences)

    # ✅ Smart Role dropdown
    # Categorize all jobs
    roles = sorted(list({categorize_role(job["title"]) for job in jobs}))
    roles.insert(0, "All")
    selected_role = st.sidebar.selectbox("Role", roles)

    return selected_company, selected_location, selected_experience, selected_role
