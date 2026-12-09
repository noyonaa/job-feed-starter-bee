# Engineering Task – Notes

- Fixed case-sensitive city alias matching using lowercase normalization.
- Fixed experience parsing to extract the minimum number from ranges.
- Fixed duplicate detection using case-insensitive fields and canonicalized URLs.
- Added `search()` with city, role and fresher filters.
- Added newest-first sorting using `posted_on`.
- Built a FastAPI application exposing GET `/jobs`.
- Added five automated search tests; all eight tests pass.
- Original tests were not modified.
- Used FastAPI and Uvicorn for the HTTP API.
- Dataset contains 325 fictional job records; no real job listings were used.