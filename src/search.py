from duckduckgo_search import DDGS

def search_news(query: str, max_results: int = 6) -> list[dict]:
    """Search the public web. No search API key is required."""
    results = DDGS().text(
        f"{query} latest news",
        region="wt-wt",
        safesearch="moderate",
        timelimit="w",
        max_results=max_results,
    )
    cleaned = []
    seen = set()
    for item in results or []:
        url = item.get("href") or item.get("url")
        title = item.get("title") or "Untitled article"
        if not url or url in seen:
            continue
        seen.add(url)
        cleaned.append({
            "title": title,
            "url": url,
            "snippet": item.get("body", "") or "",
            "source": item.get("source", "") or url.split("/")[2],
            "published": item.get("date", "") or "Date not provided by search",
        })
    return cleaned
