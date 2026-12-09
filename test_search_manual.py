
from jobfeed.feed import load, search

jobs = load()

# Test 1: Fresher jobs in Pune
pune_jobs = search(jobs, city="Pune")
print("Pune fresher jobs:", len(pune_jobs))

# Test 2: Analyst jobs
analyst_jobs = search(jobs, role_contains="analyst")
print("Analyst fresher jobs:", len(analyst_jobs))

# Test 3: Both filters together
pune_analysts = search(
    jobs,
    city="Pune",
    role_contains="analyst"
)
print("Pune analyst jobs:", len(pune_analysts))

# Test 4: All jobs, including experienced roles
all_jobs = search(jobs, fresher_only=False)
print("All jobs:", len(all_jobs))

# Test 5: Newest first
if pune_jobs:
    print("Newest Pune job:", pune_jobs[0]["posted_on"])
