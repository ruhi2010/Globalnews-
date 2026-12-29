from dotenv import load_dotenv

load_dotenv()

import os
from dataclasses import dataclass
import streamlit as st


@dataclass(frozen=True)
class Settings:
    groq_api_key: str
    model: str

def get_settings() -> Settings:
    key = os.getenv("GROQ_API_KEY", "")
    try:
        key = key or st.secrets.get("GROQ_API_KEY", "")
        model = st.secrets.get("GROQ_MODEL", os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile"))
    except Exception:
        model = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
    if not key:
        raise RuntimeError("GROQ_API_KEY is missing. Add it to .env or Streamlit secrets.")
    return Settings(groq_api_key=key, model=model)
