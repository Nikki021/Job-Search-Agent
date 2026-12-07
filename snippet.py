import schedule
import time
from jobspy import scrape_jobs
import pandas as pd

# Search configuration
SEARCH_TERMS = [
    "AI Engineer",
    "Full Stack Engineer",
]

LOCATION = "Dallas, TX"
RESULTS_PER_SEARCH = 10
OUTPUT_FILE = "linkedin_jobs.csv"

def job_search():
    all_jobs = []

    for role in SEARCH_TERMS:
        print(f"Searching LinkedIn for: {role}")

        try:
            jobs = scrape_jobs(
                site_name=["linkedin"],
                search_term=role,
                location=LOCATION,
