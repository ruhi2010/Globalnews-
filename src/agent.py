from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from src.search import search_news
from src.articles import extract_article

SYSTEM_PROMPT = """You are NewsPulse, a careful news research analyst.
Use ONLY the supplied search results and extracted article text as evidence.
Write a concise, balanced report with:
1. Executive summary
2. Key developments (bullets)
3. Why it matters
4. Different perspectives / uncertainty
5. What to watch next
Cite claims inline using [1], [2], etc. corresponding to the numbered sources.
Do not invent facts, dates, quotes, statistics, or sources. Distinguish reported facts from analysis.
If evidence is thin or sources conflict, say so clearly. Do not claim that every article was fully accessible.
"""

def research_news(topic: str, max_results: int = 6, model: str = "llama-3.3-70b-versatile") -> dict:
    articles = search_news(topic, max_results=max_results)
    if not articles:
        raise RuntimeError("No search results were returned. Try a broader topic or retry later.")

    evidence = []
    for index, article in enumerate(articles, start=1):
        body = extract_article(article["url"])
        article["extracted"] = bool(body)
        evidence.append(
            f"""SOURCE [{index}]
Title: {article['title']}
URL: {article['url']}
Search snippet: {article['snippet']}
Extracted article text: {body if body else '[Full text unavailable; use search snippet only]'}
"""
        )

    llm = ChatGroq(model=model, temperature=0.2, max_tokens=1800)
    response = llm.invoke([
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=f"Research topic: {topic}\n\nEvidence:\n" + "\n\n".join(evidence)),
    ])
    return {"report": response.content, "articles": articles}
