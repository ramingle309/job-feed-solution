**Live:** https://job-feed-solution-ja4w.onrender.com/jobs?city=Pune&q=analyst (Render free tier, may take ~50 s to wake up)


# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. Three tests fail today. See `ISSUE.md`.

## API (backend track)
`pip install -r requirements.txt && python app.py` then `GET /jobs?city=Pune&q=analyst`
(`fresher_only=false` to include experienced posts). Returns JSON, newest first.
Deploy on Render: New Web Service -> this repo -> build `pip install -r requirements.txt`, start `gunicorn app:app`.
