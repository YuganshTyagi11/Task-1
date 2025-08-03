# Court-Data Fetcher & Mini-Dashboard (Task 1)

## Overview
Minimal Flask app that accepts Case Type / Number / Filing Year and returns case metadata. Includes a demo mode (enter `DEMO` as case type) so it works out-of-the-box.

## Demo Case
- Case Type: DEMO
- Case Number / Year: any value
- Returns hardcoded parties, filing date, next hearing date.

## Setup Instructions

1. Clone/unzip repository.
2. (Optional) Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # on Windows use `venv\Scripts\activate`
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the app:
   ```bash
   python app.py
   ```
5. Open in browser: http://localhost:5000
6. Use `DEMO` as case type to see working output immediately.

## Database
SQLite file `court_queries.db` will be created after the first query. It logs all inputs and raw HTML responses.

## CAPTCHA Strategy
Currently no CAPTCHA for demo. For real court scraping you must inspect the target court site, handle viewstate or CAPTCHA manually, or integrate Playwright for automated token retrieval.

## To Extend for Real Court
1. Edit `scraper.py` and replace the placeholder URL and parsing logic with actual form target and HTML selectors.  
2. Use browser DevTools to capture request structure and adapt payload.  
3. If CAPTCHA appears, add a manual prompt or integrate a solver.  

## Docker (optional)
Build and run:
```bash
docker build -t courtfetcher .
docker run -p 5000:5000 courtfetcher
```

## License
MIT or Apache-2.0 (choose one in your GitHub repo)
