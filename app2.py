import os

import streamlit as st
import requests
from urllib.parse import urlencode

# === GOOGLE API CONFIG ===
# Keys are read from environment variables (or .streamlit/secrets.toml), never hard-coded.
API_KEY = os.getenv("GOOGLE_API_KEY") or st.secrets.get("GOOGLE_API_KEY", "")
SEARCH_ENGINE_ID = os.getenv("SEARCH_ENGINE_ID") or st.secrets.get("SEARCH_ENGINE_ID", "")

# === SEARCH FUNCTION ===
def search_companies(query):
    params = {
        "q": query,
        "key": API_KEY,
        "cx": SEARCH_ENGINE_ID,
        "num": 5
    }
    url = f"https://www.googleapis.com/customsearch/v1?{urlencode(params)}"
    response = requests.get(url)
    return response.json()

# === EXTRACT FUNCTION ===
def extract_company_info(results):
    competitors = []
    for item in results.get("items", []):
        company = {
            "Name": item.get("title"),
            "Description": item.get("snippet"),
            "URL": item.get("link"),
            "Source": item.get("displayLink"),
            "Founded": "Try LinkedIn page / Crunchbase",
            "Funding": "Check Crunchbase",
            "Location": "Usually on website / LinkedIn"
        }
        competitors.append(company)
    return competitors

# === STREAMLIT FRONTEND ===
st.set_page_config(page_title="Competitor Analysis Bot", layout="centered")
st.title("🤖 Competitor Analysis Bot")

st.markdown("Use this tool to discover top competitors based on your industry, keywords, and target engagement!")

# User Inputs
industry = st.text_input("Enter Industry")
keywords = st.text_input("Enter Keywords (comma-separated)")
engagement = st.text_input("Engagement Focus (e.g., 'most active on social media')")

if st.button("Find Competitors"):
    if industry and keywords and engagement:
        query = f"Top companies in {industry} industry related to {keywords} with {engagement}"
        with st.spinner("Fetching competitors..."):
            results = search_companies(query)
            companies = extract_company_info(results)

        if companies:
            st.subheader("🔍 Top 5 Competitors")
            for i, comp in enumerate(companies, 1):
                st.markdown(f"### {i}. {comp['Name']}")
                st.write(f"**Description:** {comp['Description']}")
                st.write(f"**URL:** {comp['URL']}")
                st.write(f"**Source:** {comp['Source']}")
                st.write(f"**Location:** {comp['Location']}")
                st.write(f"**Founded:** {comp['Founded']}")
                st.write(f"**Funding:** {comp['Funding']}")
                st.markdown("---")
        else:
            st.warning("No competitors found.")
    else:
        st.error("Please fill in all the fields above.")
