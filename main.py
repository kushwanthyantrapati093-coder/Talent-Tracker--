import streamlit as st
from utils.scraper import scrape_all_jobs, load_cache
from utils.helpers import filter_jobs
from components.sidebar import render_sidebar
from components.job_card import render_job
from components.animated_ui import apply_css

st.set_page_config(page_title="AI Job Agent", layout="wide")
apply_css()
 
st.markdown("""
    <h1 style='text-align: center; color: #FFFFFF;'>
         Talent Track 🚀
    </h1>
""", unsafe_allow_html=True)


# Load jobs (cache first)
jobs = scrape_all_jobs()

if not jobs:
    st.info("Scraping jobs... This may take a while!")
    jobs = scrape_all_jobs()
    st.success(f"Scraped {len(jobs)} jobs!")

# Sidebar filters
# New with Role
selected_company, selected_location, selected_experience, selected_role = render_sidebar(jobs)
filtered_jobs = filter_jobs(jobs, selected_company, selected_location, selected_experience, selected_role)



st.subheader(f"Showing {len(filtered_jobs)} Jobs")
for job in filtered_jobs:
    render_job(job)


if st.button("🔄 Refresh Python Jobs"):
    jobs = scrape_all_jobs()
    st.success(f"Scraped {len(jobs)} Python jobs from multiple sites 🚀")
