# Python-Selenium

Browser automation practice scripts using Selenium WebDriver with Python - login flows, checkboxes, screenshots, file handling, pytest and WhatsApp/web automation experiments.

## Examples in this repo

- `checkbox.py`, `email_checkbox_click_task.py` - interacting with checkboxes
- `screenshot_in_Selenium.py` - capturing screenshots
- `pytest_module.py` - pytest practice
- `search_anything_in_file.py` - searching for text in a file and printing matching line numbers
- `bankingappp.py` - banking site automation practice
- `file_handling.py` and related files - file handling with automation
- `instagram_login_selenium.py`, `instagram_auto_post.py`, `instagram_post_caption.py` - Instagram automation practice
- `alnafi_login_selenium.py` - alnafi.com login practice
- `rediff_links_scraper.py` - scraping links from a page
- `scheduled_email_sender.py` - scheduled email sending
- `check_whatsapp_working_links.py` - checking WhatsApp links

Many files are learning/practice scripts from different sessions.

## Setup

```bash
pip install -r requirements.txt
```

You also need a browser (Chrome/Edge/Firefox) and its matching WebDriver.

## Usage

```bash
python3 checkbox.py
```

> Note: keep credentials in environment variables, never hard-coded in scripts, and avoid committing personal data files (contacts, spreadsheets, databases, screenshots) - see `.gitignore`.

## Tech

- Python 3
- Selenium WebDriver
- pytest
