
from jobfeed.feed import search


def sample_jobs():
    return [
        {
            "id": "J001",
            "title": "Data Analyst",
            "company": "Acme",
            "city": "PUNE",
            "experience": "0-2 yrs",
            "posted_on": "2026-11-30",
            "url": "https://example.com/1"
        },
        {
            "id": "J002",
            "title": "Senior Data Analyst",
            "company": "Orbit",
            "city": "Pune",
            "experience": "5+ years",
            "posted_on": "2026-11-29",
            "url": "https://example.com/2"
        },
        {
            "id": "J003",
            "title": "Frontend Developer",
            "company": "Pixel",
            "city": "bangalore",
            "experience": "Fresher",
            "posted_on": "2026-12-01",
            "url": "https://example.com/3"
        },
    ]


def test_search_filters_by_city():
    results = search(sample_jobs(), city="pune")

    assert len(results) == 1
    assert results[0]["city"] == "Pune"


def test_search_filters_by_role_case_insensitively():
    results = search(sample_jobs(), role_contains="ANALYST")

    assert len(results) == 1
    assert results[0]["title"] == "Data Analyst"


def test_search_returns_only_fresher_jobs_by_default():
    results = search(sample_jobs())

    assert len(results) == 2
    assert all(
        job["experience"] != "5+ years"
        for job in results
    )


def test_search_sorts_newest_first():
    results = search(sample_jobs())

    dates = [job["posted_on"] for job in results]

    assert dates == sorted(dates, reverse=True)


def test_search_combines_city_and_role_filters():
    results = search(
        sample_jobs(),
        city="Pune",
        role_contains="analyst"
    )

    assert len(results) == 1
    assert results[0]["title"] == "Data Analyst"
