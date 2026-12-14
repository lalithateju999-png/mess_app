# Mess App
Students can see today's mess menu and rate each meal.

## Version 1
- Show today's breakfast, lunch and dinner
- Rate each meal from 1 to 5
- Show the average rating

## Not in version 1
- Login or user accounts
- Written comments on meals

## Live
https://mess-app.lalitha-projects.workers.dev

## Run and deploy
- Create the local table (first time): `uv run pywrangler d1 execute mess-db --local --file=schema.sql`
- Run on your laptop: `uv run pywrangler dev`
- Publish: `uv run pywrangler deploy`

## Known limitations
- Ratings can be faked with a private window or a script
- Rating opens at 7:30, 12:30 and 19:30 (breakfast, lunch, dinner) and closes at midnight IST
- The Kadamba (Veg) menu is a copy and must be updated by hand in `src/menu.py`

## Setup
- Node.js v24.24.0
- uv 0.13.15

## Tools
- Backend: Python (FastAPI) on Cloudflare Workers
- Database: Cloudflare D1
- Frontend: HTML and JavaScript