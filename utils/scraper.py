import requests
from bs4 import BeautifulSoup
import json
import os

CACHE_FILE = "data/jobs_cache.json"

# List of roles/keywords to scrape
KEYWORDS = ["python developer", "data scientist", "machine learning", "gen ai"]

def scrape_naukri_jobs(keyword):
    url = f"https://www.naukri.com/{keyword.replace(' ', '-')}-jobs"
    headers = {"User-Agent": "Mozilla/5.0"}
    r = requests.get(url, headers=headers)
    soup = BeautifulSoup(r.text, "html.parser")

    jobs = []
    for job in soup.find_all("article", class_="jobTuple"):
        title_tag = job.find("a", class_="title")
        company_tag = job.find("a", class_="subTitle")
        location_tag = job.find("li", class_="location")

        if not title_tag or not company_tag:
            continue

        title = title_tag.text.strip()
        company = company_tag.text.strip()
        location = location_tag.text.strip() if location_tag else "Not specified"
        link = title_tag["href"]

        if keyword.split()[0] in title.lower():  # simple check
            jobs.append({
                "source": "Naukri",
                "title": title,
                "company": company,
                "location": location,
                "experience": "Fresher",  # default
                "role": categorize_role(title),
                "link": link
            })
    return jobs


def scrape_linkedin_jobs(keyword):
    url = f"https://www.linkedin.com/jobs/search?keywords={keyword.replace(' ', '%20')}&location=India"
    headers = {"User-Agent": "Mozilla/5.0"}
    r = requests.get(url, headers=headers)
    soup = BeautifulSoup(r.text, "html.parser")

    jobs = []
    for job in soup.find_all("div", class_="base-card"):
        title_tag = job.find("h3", class_="base-search-card__title")
        company_tag = job.find("h4", class_="base-search-card__subtitle")
        location_tag = job.find("span", class_="job-search-card__location")
        link_tag = job.find("a", class_="base-card__full-link")

        if not title_tag or not company_tag or not link_tag:
            continue

        title = title_tag.text.strip()
        company = company_tag.text.strip()
        location = location_tag.text.strip() if location_tag else "Not specified"
        link = link_tag["href"]

        if keyword.split()[0] in title.lower():
            jobs.append({
                "source": "LinkedIn",
                "title": title,
                "company": company,
                "location": location,
                "experience": "Fresher",
                "role": categorize_role(title),
                "link": link
            })
    return jobs


def scrape_indeed_jobs(keyword):
    url = f"https://in.indeed.com/jobs?q={keyword.replace(' ', '+')}&l=India"
    headers = {"User-Agent": "Mozilla/5.0"}
    r = requests.get(url, headers=headers)
    soup = BeautifulSoup(r.text, "html.parser")

    jobs = []
    for job in soup.find_all("div", class_="job_seen_beacon"):
        title_tag = job.find("h2", class_="jobTitle")
        company_tag = job.find("span", class_="companyName")
        location_tag = job.find("div", class_="companyLocation")
        link_tag = job.find("a")

        if not title_tag or not company_tag or not link_tag:
            continue

        title = title_tag.text.strip()
        company = company_tag.text.strip()
        location = location_tag.text.strip() if location_tag else "Not specified"
        link = "https://in.indeed.com" + link_tag["href"]

        if keyword.split()[0] in title.lower():
            jobs.append({
                "source": "Indeed",
                "title": title,
                "company": company,
                "location": location,
                "experience": "Fresher",
                "role": categorize_role(title),
                "link": link
            })
    return jobs


# ✅ Categorize role function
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


# Scrape all roles
def scrape_all_jobs():
    all_jobs = []
    for keyword in KEYWORDS:
        try:
            all_jobs.extend(scrape_naukri_jobs(keyword))
        except Exception as e:
            print(f"Naukri error ({keyword}): {e}")
        try:
            all_jobs.extend(scrape_linkedin_jobs(keyword))
        except Exception as e:
            print(f"LinkedIn error ({keyword}): {e}")
        try:
            all_jobs.extend(scrape_indeed_jobs(keyword))
        except Exception as e:
            print(f"Indeed error ({keyword}): {e}")

    save_cache(all_jobs)
    return all_jobs


# Cache functions
def save_cache(jobs):
    os.makedirs("data", exist_ok=True)
    with open(CACHE_FILE, "w", encoding="utf-8") as f:
        json.dump(jobs, f, indent=2, ensure_ascii=False)


def load_cache():
    if os.path.exists(CACHE_FILE):
        try:
            with open(CACHE_FILE, "r", encoding="utf-8") as f:
                content = f.read().strip()
                if not content:
                    return []
                return json.loads(content)
        except json.JSONDecodeError:
            return []
    return []
