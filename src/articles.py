import trafilatura

def extract_article(url: str) -> str:
    """Download and extract readable article text; returns empty string on failure."""
    try:
        downloaded = trafilatura.fetch_url(url)
        if not downloaded:
            return ""
        return (trafilatura.extract(downloaded, include_comments=False, include_tables=False) or "")[:12000]
    except Exception:
        return ""
