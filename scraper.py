import requests
from bs4 import BeautifulSoup

def fetch_case(case_type, case_number, filing_year):
    '''
    Demo stub: if case_type == 'DEMO', returns hardcoded data.
    Otherwise, placeholder for Lucknow District Court scraping; user must replace URL/selectors.
    '''
    if case_type.upper() == "DEMO":
        metadata = {
            "parties": ["Charlie vs Delta"],
            "filing_date": "2024-01-15",
            "next_hearing": "2025-09-01",
            "latest_pdf": None
        }
        raw_html = "<html><body>Demo case data for friend</body></html>"
        return metadata, raw_html

    # Placeholder: adapt to actual Lucknow district court search form.
    search_url = "https://districts.ecourts.gov.in/lucknow/case-search"  # example base; adjust after inspection
    payload = {
        "caseType": case_type,
        "caseNumber": case_number,
        "filingYear": filing_year
    }
    headers = {
        "User-Agent": "Mozilla/5.0 (compatible; CourtFetcher/1.0)"
    }
    try:
        resp = requests.post(search_url, data=payload, headers=headers, timeout=15)
        resp.raise_for_status()
    except Exception as e:
        raise RuntimeError(f"Fetch failed: {e}")

    raw_html = resp.text
    soup = BeautifulSoup(raw_html, "html.parser")
    parties = ["<parsed party placeholder>"]
    filing_date = "Unknown"
    next_hearing = "Unknown"
    pdf_url = None

    metadata = {
        "parties": parties,
        "filing_date": filing_date,
        "next_hearing": next_hearing,
        "latest_pdf": pdf_url
    }
    return metadata, raw_html
