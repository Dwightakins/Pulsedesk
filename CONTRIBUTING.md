# Contributing to PulseDesk

Thanks for helping out. Small, focused pull requests are the easiest to review and merge.

## Set up

    git clone https://github.com/Dwightakins/Pulsedesk.git
    cd Pulsedesk
    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -e ".[dev]"
    cp .env.example .env             # then fill in your own keys

Run the tests. They don't need API keys or internet access:

    pytest

## The easiest first contribution: add a news source

All sources live in `pulsedesk/sources.json`. Each entry looks like this:

    "techcabal": {
      "url": "https://techcabal.com",
      "category": "Tech",
      "selectors": {
        "article": "article, div[class*=\"post\"]",
        "title": "h1, h2, h3"
      }
    }

- `url`: the page that lists the latest stories
- `category`: one of `Tech`, `Business`, `Finance`, `Entertainment`
- `selectors.article`: CSS selector for each story block on the page
- `selectors.title`: CSS selector for the headline inside that block

To check your source pulls real headlines before you open a PR:

    python -m pulsedesk.scrapers

That scrapes every source and prints what it found, without calling the AI or sending email. Then run `pytest` to confirm the file is still valid.

## Other ways to help

- Fix a source that has stopped returning articles (sites change their layout)
- Improve the email template in `pulsedesk/email_sender.py`
- Pick up anything on the Roadmap in the README
- Report bugs using the issue templates

## Pull request checklist

- [ ] `pytest` passes
- [ ] No API keys, passwords or real email addresses in the code, logs or screenshots
- [ ] New behaviour has a test where it makes sense
- [ ] The PR description says what changed and why

## Code style

Keep it simple and readable. Match the style of the surrounding code. Use type hints on new functions.
