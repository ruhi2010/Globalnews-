# NewsPulse AI — Agentic News Research Assistant

NewsPulse AI searches the public web for recent coverage, attempts to extract article text, and uses a Groq-hosted open model to produce a cited news intelligence report.

## Features

- Topic-based web search using DuckDuckGo (no search API key).
- Article text extraction using Trafilatura.
- LLM synthesis through Groq's developer/free tier (subject to provider quotas and model availability).
- Source links displayed alongside the report.
- Streamlit user interface.
- GitHub Actions CI workflow.

## Architecture

```text
User topic
   ↓
Streamlit UI
   ↓
News research agent
   ├── DuckDuckGo web search
   ├── Trafilatura article extraction
   └── Groq LLM analysis
          ↓
Cited news intelligence report + source links
```

## 1. Requirements

- Python 3.10 or 3.11 recommended.
- A free Groq developer account and API key: https://console.groq.com/
- Git and a GitHub account.

The app does not use a paid OpenAI API. Groq's free access has rate limits and model availability can change. The configured model can be changed using `GROQ_MODEL`.

## 2. Run locally

### Windows PowerShell

```powershell
git clone https://github.com/YOUR_USERNAME/newspulse-ai.git
cd newspulse-ai
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Open `.env`, paste your Groq key, then run:

```powershell
streamlit run app.py
```

### macOS / Linux

```bash
git clone https://github.com/YOUR_USERNAME/newspulse-ai.git
cd newspulse-ai
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Add your Groq API key to `.env`, then run:

```bash
streamlit run app.py
```

## 3. Deploy on Streamlit Community Cloud

1. Push this project to a GitHub repository.
2. Visit https://share.streamlit.io/ and sign in with GitHub.
3. Select **New app**, choose the repository and branch `main`.
4. Set the main file path to `app.py`.
5. Open **App settings → Secrets** and add:

```toml
GROQ_API_KEY = ""
GROQ_MODEL = "llama-3.3-70b-versatile"
```

6. Deploy.

Never commit `.env`, API keys, or `.streamlit/secrets.toml` to GitHub.

## 4. Project structure

```text
newspulse-ai/
├── app.py
├── src/
│   ├── __init__.py
│   ├── agent.py
│   ├── articles.py
│   ├── config.py
│   └── search.py
├── tests/
│   └── test_search.py
├── .github/workflows/ci.yml
├── .streamlit/config.toml
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 5. Important limitations

- DuckDuckGo is an unofficial public search interface. It may throttle requests or change its response format.
- Some publishers block automated extraction, require subscriptions, or expose only snippets. The app marks inaccessible full text rather than pretending it read the complete article.
- Search snippets and LLM summaries are not substitutes for original reporting. Open the source links to verify important claims.
- Free LLM usage is subject to Groq's current rate limits, model availability, and terms. “Free” does not mean unlimited.
- This first version performs one research run per user request; scheduled briefings, persistent history, multi-agent verification, and email delivery are planned extensions.

## 6. Roadmap

- [ ] Add date-range and region filters.
- [ ] Add source credibility and duplicate-story grouping.
- [ ] Add multi-step claim verification and contradiction detection.
- [ ] Add downloadable PDF/Markdown reports.
- [ ] Add saved searches and daily briefing automation.
- [ ] Add optional RSS feeds and additional search providers.
- [ ] Add unit tests with mocked search and LLM responses.

## License

MIT — see `LICENSE`.
