# Market Agent: Competitor Intelligence Scanner

> This project is **Episode 4: Who else is in this market?** of [Alpha Analyst](https://alpha-analyst.github.io/#ep-market-agent), my portfolio told as a manga.

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-app-FF4B4B?logo=streamlit&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-green)

A Streamlit app that finds the top competitors in any industry in a few seconds. You describe the market, and it runs a live Google search and returns a short list of companies with a description, website and source for each.

**Use cases:** first-pass market mapping, deal sourcing, and competitive landscaping before a pitch or an investment memo.

## How it works

```
Industry + keywords + engagement focus
        │
        ▼
Query builder ──► Google Custom Search API ──► Parse results ──► Competitor cards in Streamlit
```

1. You enter an **industry** (for example "Healthcare"), **keywords** ("mental health, diagnostics") and an **engagement focus** ("most active on LinkedIn").
2. The app turns them into one targeted search query.
3. The top 5 results become competitor profiles: name, description, URL and source domain.

## Quick start

```bash
git clone https://github.com/Alpha-analyst/Market-Agent-.git
cd Market-Agent-
pip install -r requirements.txt

# Your own Google Custom Search credentials
export GOOGLE_API_KEY="your-api-key"
export SEARCH_ENGINE_ID="your-search-engine-id"

streamlit run app2.py
```

You can also put the two keys in `.streamlit/secrets.toml`. That file is in `.gitignore`, so it never gets committed.

## Tech stack

- **Python** and **Streamlit** for the interface
- **Google Custom Search JSON API** for live results
- **requests** for the HTTP calls

## Roadmap

- [ ] Add founding year, funding and HQ from Crunchbase or LinkedIn
- [ ] Export results to CSV or Excel
- [ ] Charts comparing competitors by size and funding
- [ ] Deploy on Streamlit Community Cloud

## Author

<a href="https://github.com/Alpha-analyst"><img src="https://raw.githubusercontent.com/Alpha-analyst/Alpha-analyst/main/assets/avatar.png" width="60" align="left" style="margin-right:12px;border-radius:50%" alt="Subhadip Pal"></a>

**Subhadip Pal**, MBA (Business Analytics & Finance) · [GitHub](https://github.com/Alpha-analyst) · mr.subhadip.pal@gmail.com
