import streamlit as st
from src.agent import research_news
from src.config import get_settings

st.set_page_config(page_title="NewsPulse AI", page_icon="📰", layout="wide")
st.markdown("""
<style>
.block-container {padding-top: 2rem; max-width: 1180px;}
[data-testid="stAppViewContainer"] {background: linear-gradient(135deg,#0b1020 0%,#111827 55%,#10152a 100%);}
.news-card {padding:1rem 1.1rem;border:1px solid #29344d;border-radius:14px;background:#151e32;margin:.6rem 0;}
.muted {color:#9aa8c2;}
</style>
""", unsafe_allow_html=True)

st.title("📰 NewsPulse AI")
st.caption("An agentic news research assistant powered by web search and a free-tier LLM.")
with st.sidebar:
    st.header("⚙️ Settings")
    st.write("**LLM provider:** Groq")
    st.write("**Search:** DuckDuckGo")
    st.write("**Article extraction:** Trafilatura")
    st.divider()
    st.caption("Add GROQ_API_KEY to your environment or Streamlit secrets.")
    max_results = st.slider("Articles to research", 3, 10, 6)
    st.caption("Search results and article availability depend on public websites and rate limits.")

topic = st.text_input("What news should I investigate?", placeholder="e.g. Latest developments in generative AI in healthcare")
col1, col2 = st.columns([1, 4])
with col1:
    run = st.button("Research news", type="primary", use_container_width=True)
with col2:
    st.caption("Try: AI regulation, climate technology, cybersecurity, global markets, or a company name.")

if run:
    if not topic.strip():
        st.warning("Enter a topic to get started.")
    else:
        try:
            settings = get_settings()
            with st.status("Researching the web and analysing articles…", expanded=True) as status:
                st.write("Searching the web for relevant coverage.")
                result = research_news(topic.strip(), max_results=max_results, model=settings.model)
                status.update(label="Research complete", state="complete", expanded=False)
            st.subheader("News intelligence report")
            st.markdown(result["report"])
            st.divider()
            st.subheader("Articles reviewed")
            for article in result["articles"]:
                st.markdown(
                    f'<div class="news-card"><b>{article["title"]}</b><br>'
                    f'<span class="muted">{article["source"]} · {article["published"]}</span><br>'
                    f'<a href="{article["url"]}" target="_blank">Read original article ↗</a>'
                    f'<p>{article["snippet"]}</p></div>',
                    unsafe_allow_html=True,
                )
        except Exception as exc:
            st.error(f"Research failed: {exc}")
            st.info("Check your GROQ_API_KEY, internet connection, and the setup instructions in README.md.")

st.divider()
st.caption("NewsPulse AI · Verify important claims against the linked original reporting. AI summaries can contain errors.")
