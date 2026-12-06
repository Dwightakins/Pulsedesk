# PulseDesk

**Stop scrolling through news sites every morning. PulseDesk delivers your personalized business intelligence digest before your first cup of coffee, and again before you leave the office.**

An AI-powered news agent. The AI goes through the web, scrapes the latest Nigerian tech, business, finance, and entertainment news, summarizes it, and sends it to your inbox twice a day.

Built by [Dwight Akinyanju](https://github.com/Dwightakins)

[![Tests](https://github.com/Dwightakins/Pulsedesk/actions/workflows/tests.yml/badge.svg)](https://github.com/Dwightakins/Pulsedesk/actions/workflows/tests.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

---

## The Problem

Founders and executives waste 30-45 minutes every morning scanning multiple news sources to stay informed. Most of what they read is noise. The signal gets buried.

## The Solution

PulseDesk runs automatically at 7am and 6pm, goes through the web for the latest Nigerian news, uses AI to extract only what matters, scores each story by relevance, and delivers a clean branded email digest. Zero effort from the reader.

---

## How It Works

    Scrape (AI goes through the web for the latest news)
         |
    Summarize (AI, relevance scoring 0-1)
         |
    Filter (only 60%+ relevance makes the cut)
         |
    Format (branded HTML email with Morning/Evening editions)
         |
    Deliver (Gmail SMTP, twice daily)

**The entire pipeline runs in about a minute.**

---

## What It Covers

| Category | Coverage |
|----------|----------|
| Tech | Startups, funding, product launches, digital economy |
| Business | Economy, policy, market updates, industry reports |
| Finance | Stocks, bonds, economic analysis, investment |
| Entertainment | Lifestyle, culture, celebrity news |

Sources live in [`pulsedesk/sources.json`](pulsedesk/sources.json). Add, remove or swap sites there without touching the code, or point `PULSEDESK_SOURCES` at your own file.

---

## Architecture

| File | What It Does |
|------|-------------|
| `pulsedesk/sources.json` | The news sites PulseDesk reads, with the CSS selectors for each |
| `pulsedesk/scrapers.py` | Concurrent web scraping with retry logic, timeout handling, fallback extraction, and URL normalization |
| `pulsedesk/summarizer.py` | AI integration for article summarization and relevance scoring |
| `pulsedesk/email_sender.py` | HTML email builder with branded Morning/Evening templates and SMTP delivery |
| `pulsedesk/cli.py` | Pipeline orchestrator with CLI interface and twice-daily scheduler |
| `main.py` | Runs PulseDesk straight from a cloned repo |
| `tests/` | Offline tests (no API keys or internet needed) |

---

## Quick Start

Requires Python 3.10 or newer.

**1. Clone and install**

    git clone https://github.com/Dwightakins/Pulsedesk.git
    cd Pulsedesk
    pip install -e .

This installs PulseDesk and gives you the `pulsedesk` command. (`pip install -r requirements.txt` and `python main.py` still work too.)

**2. Configure environment**

Copy the example settings file and fill in your values:

    cp .env.example .env

    GMAIL_USER=your_gmail@gmail.com
    GMAIL_PASSWORD=your_gmail_app_password
    RECIPIENT_EMAIL=recipient@gmail.com
    GROQ_API_KEY=your_groq_api_key

Gmail App Password: myaccount.google.com > Security > App passwords

AI provider key: PulseDesk currently uses Groq (console.groq.com). The provider can be swapped in `summarizer.py`.

**3. Send your first digest**

    pulsedesk --now

**4. Schedule twice-daily delivery**

    pulsedesk --schedule

**Or run it free on GitHub Actions**

Fork the repo, add `GMAIL_USER`, `GMAIL_PASSWORD`, `RECIPIENT_EMAIL` and `GROQ_API_KEY` under Settings > Secrets and variables > Actions, and the included workflow sends the digest twice a day.

---

## Usage

    pulsedesk --now                    Send Morning digest now
    pulsedesk --now Evening            Send Evening digest now
    pulsedesk --schedule               Schedule at 07:00 and 18:00
    pulsedesk --schedule 06:00 19:00   Custom morning and evening times
    pulsedesk --help                   Show help

Swap `pulsedesk` for `python main.py` if you didn't install the package.

Optional settings (see `.env.example`):

| Variable | What it does |
|----------|-------------|
| `SUBSCRIBERS` | Comma-separated list of recipients |
| `GROQ_MODEL` | Use a different model |
| `PULSEDESK_SOURCES` | Path to your own sources file |
| `PULSEDESK_HISTORY` | Where sent-article history is stored (default `sent_history.json`) |

---

## Tech Stack

- **Python 3.10+** with concurrent futures for parallel scraping
- **BeautifulSoup4** for HTML parsing and article extraction
- **AI model API** for intelligent summarization and relevance scoring
- **SMTP** for email delivery via Gmail
- **Schedule** for automated twice-daily execution

---

## What Makes This Different

Most newsletter tools require manual curation. PulseDesk is fully autonomous. Set it once, and it delivers value every morning and evening without intervention. The AI does not just summarize. It scores relevance so the reader sees the most important stories first.

---

## Roadmap

- [ ] Web-based signup page for subscribers
- [ ] Admin dashboard for source and subscriber management
- [ ] n8n/Make.com integration for visual workflow automation
- [ ] Multi-subscriber support with personalized topic preferences
- [ ] Weekly deep-dive research edition (premium tier)

---

## Contributing

Contributions are welcome. The easiest first PR is adding a news source in `pulsedesk/sources.json`. See [CONTRIBUTING.md](CONTRIBUTING.md) for setup, how to test a source, and the PR checklist.

Found a bug or want a source added? [Open an issue](https://github.com/Dwightakins/Pulsedesk/issues/new/choose).

---

## License

[MIT](LICENSE)

---

Built with purpose.
