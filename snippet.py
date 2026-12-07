
from jobspy import scrape_jobs

# Search configuration
SEARCH_TERMS = [
    "AI Engineer",
    "Full Stack Engineer",
]

LOCATION = "Dallas, TX"
RESULTS_PER_SEARCH = 10

all_jobs = []

for role in SEARCH_TERMS:
    print(f"Searching LinkedIn for: {role}")

    try:
        jobs = scrape_jobs(
            site_name=["linkedin"],
            search_term=role,
            location=LOCATION,
            results_wanted=RESULTS_PER_SEARCH,
            hours_old=72,
            country_indeed="USA",
        )

        all_jobs.append(jobs)

        print(f"Found {len(jobs)} postings")

    except Exception as e:
        print(f"Error searching for {role}: {e}")

if all_jobs:
    import pandas as pd

    # Combine results from both searches
    jobs_df = pd.concat(all_jobs, ignore_index=True)

    # Remove duplicate postings
    if "job_url" in jobs_df.columns:
        jobs_df = jobs_df.drop_duplicates(subset=["job_url"])

    # Save results
    jobs_df.to_csv("linkedin_jobs.csv", index=False)

    print(f"\nSaved {len(jobs_df)} jobs to linkedin_jobs.csv")

else:
    print("No jobs found.")
