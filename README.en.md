<p align="center">
  <img src="logo.svg" width="60" alt="Douyin Roast logo">
</p>

<h1 align="center">Douyin Roast</h1>

<p align="center">
  <em>AI-powered Douyin personality analyzer — savage, sharable, screenshot-worthy.</em>
</p>

<p align="center">
  <a href="./README.md">中文版</a>
</p>

---

## Overview

Douyin Roast is a single-user Douyin personality analyzer. Paste a user link → scrape their profile & latest videos → AI generates a 15-dimension personality report with roast cards, strengths, weaknesses, and account valuation.

Forked from [X-POSE](https://github.com/gokuscraper/x-pose), adapted for Douyin.

## Screenshots

<p float="left">
  <img src="case/cn/gazige1_2_profile.png" width="30%" alt="Profile & about">
  <img src="case/cn/gazige1_3_analysis_a.png" width="30%" alt="Roast card">
  <img src="case/cn/gazige1_4_analysis_b.png" width="30%" alt="Analysis cards">
</p>

## Features

- **Scrape** — fetches profile info + latest videos via Playwright/CloakBrowser (no login required)
- **Analyze** — sends profile + video list to DeepSeek V4 Pro and returns structured JSON
- **15 Report Cards** — about, roast, strengths, weaknesses, love life, money, health, and more
- **Download as Image** — one-click PNG screenshot via html2canvas (4 sections + full bundle)
- **Account Valuation** — estimates the account's market value using a weighted formula (followers × 0.23 + avg_likes × 0.3)
- **Bilingual UI** — Simplified Chinese / English toggle
- **1-Click Concurrency Limit** — prevents server overload on Streamlit Cloud

## Quick Start

### Try it online

👉 **[douyin8.streamlit.app](https://douyin8.streamlit.app)**

### Run locally

```bash
# 1. Clone
git clone https://github.com/gokuscraper/x-pose.git
cd x-pose

# 2. Install Python deps
pip install -r requirements.txt

# 3. Install Playwright browsers (required by CloakBrowser)
playwright install chromium

# 4. Configure API key
# Create .streamlit/secrets.toml with:
# OPENCODE_API_KEY = "sk-your-key-here"
# SILICON_API_KEY = "sk-your-key-here"

# 5. Run
streamlit run streamlit_app.py
```

### API Key

Douyin Roast supports two AI backends:
- **OpenCode** (free, no key needed for limited usage) — `OPENCODE_API_KEY`
- **SiliconFlow** (fallback) — get your key from [SiliconFlow Console](https://cloud.siliconflow.cn)

## Project Structure

```
x-pose/
├── streamlit_app.py        # Home page — link input → scrape
├── pages/
│   └── 1_Analysis.py       # Analysis report page (profile + stats + AI cards)
├── lib/
│   ├── ai.py               # AI prompt & API call (douyin-adapted)
│   ├── tweet_utils.py      # Video formatting & stats
│   └── sidebar.py          # Sidebar navigation
├── scraper/
│   ├── worker.py           # Subprocess entry point (avoids event-loop conflict)
│   ├── subprocess_client.py# Subprocess communication
│   ├── client.py           # CloakBrowser wrapper (response interception)
│   ├── fetcher.py          # Fetch user + videos (URL extraction)
│   ├── parser.py           # Parse raw API data → Douyin models
│   ├── models.py           # DouyinUser, DouyinVideo dataclasses
│   ├── storage.py          # Local JSON caching
│   └── config.py           # API endpoints & browser config
├── locales/
│   ├── zh.json             # Chinese UI strings
│   └── en.json             # English UI strings
├── i18n.py                 # i18n helper
├── requirements.txt
└── packages.txt            # System deps for Streamlit Cloud
```

## How It Works

```mermaid
flowchart LR
    A[Paste Douyin Link] --> B[Playwright Subprocess]
    B --> C[Profile JSON + Video List]
    C --> D[DeepSeek V4 Pro]
    D --> E[15-Field JSON Report]
    E --> F[Card Grid UI]
    F --> G[Download PNG]
```

1. **Input** — paste a Douyin user link (supports long URL `/user/{sec_uid}`, short URL `v.douyin.com/xxx`, text with embedded link)
2. **Scrape** — subprocess launches Playwright via CloakBrowser, intercepts native Douyin API responses during a single page load (profile + post list)
3. **Analyze** — trimmed profile data + video summaries sent to DeepSeek V4 Pro with a savage, witty prompt
4. **Report** — 15 cards rendered in a responsive grid with profile card, video stats, and account valuation
5. **Download** — screenshot any section or download the full bundle as PNG

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | [Streamlit](https://streamlit.io) (single-page app) |
| AI Model | [DeepSeek V4 Pro](https://platform.deepseek.ai) via OpenCode / SiliconFlow |
| Scraper | [CloakBrowser](https://cloakbrowser.com) (Playwright-based, response interception) |
| Deployment | [Streamlit Cloud](https://streamlit.io/cloud) |
| License | Apache 2.0 |

## License

[Apache 2.0](LICENSE)
