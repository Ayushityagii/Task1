# Court-Data Fetcher & Mini-Dashboard (Friend Version)

## Overview
Flask app with placeholder targeting Lucknow District Court. Demo mode works out-of-the-box with Case Type=DEMO.

## Court Chosen
Placeholder: Lucknow District Court (https://districts.ecourts.gov.in/lucknow). Replace scraping logic in `scraper.py` after inspecting real case page.

## Setup
1. Unzip / clone.
2. (Optional) Create virtualenv:
   python -m venv venv
   source venv/bin/activate
3. Install:
   pip install -r requirements.txt
4. Run:
   python app.py
5. Visit http://localhost:5000 and use `DEMO` as case type to see sample.

## CAPTCHA Strategy
Manual extension: inspect site, if CAPTCHA appears, handle by prompting user or integrate solver.

## Extend to real court
Edit `scraper.py` with the actual request endpoint and HTML parsing from Lucknow District Court.

## Docker
docker build -t courtfetcher_friend .
docker run -p 5000:5000 courtfetcher_friend

## License
MIT
