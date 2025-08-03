import requests
from bs4 import BeautifulSoup

def fetch_case(case_type, case_number, filing_year):
    '''
    Demo stub: if case_type == 'DEMO', returns hardcoded data.
    Otherwise, placeholder for real court scraping; user must replace URL/selectors.
    '''
    if case_type.upper() == "DEMO":
        metadata = {
            "parties": ["Alice vs Bob"],
            "filing_date": "2023-05-01",
            "next_hearing": "2025-08-10",
            "latest_pdf": None
        }
        raw_html = "<html><body>Demo case data</body></html>"
        return metadata, raw_html

    # Placeholder: user must adapt below to actual court site.
    search_url = "https://districts.ecourts.gov.in/faridabad/case-search"  # example, likely needs change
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
    # TODO: adjust selectors per actual site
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
