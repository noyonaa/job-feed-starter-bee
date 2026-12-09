
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from jobfeed.feed import load, search

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "jobs.json"
PUBLIC_DIR = BASE_DIR / "public"

app = FastAPI(
    title="Beep Job Feed API",
    description="A fresher-friendly job search API",
    version="1.0.0"
)


@app.get("/jobs")
def get_jobs(
    city: str | None = None,
    q: str | None = None,
    fresher_only: bool = True,
    experience: str | None = None
):
    jobs = load(str(DATA_FILE))

    results = search(
        jobs,
        city=city,
        role_contains=q,
        fresher_only=fresher_only
    )

    if experience:
        if experience == "fresher":
            results = [
                job for job in results
                if job["experience"].lower().strip()
                in {"fresher", "freshers welcome", "internship"}
            ]
        else:
            results = [
                job for job in results
                if job["experience"].lower().strip() == experience
            ]

    return results


# Serve the frontend locally.
# Vercel also serves public/ as static assets.
app.mount(
    "/",
    StaticFiles(directory=str(PUBLIC_DIR), html=True),
    name="frontend"
)
