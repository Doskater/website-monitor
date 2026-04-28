# Website Monitor

A small Python automation project that checks selected content from local demo web pages and reports whether each value changed.

## Business Problem

Small businesses often need to monitor product prices, product availability, event dates, service status pages, or competitor messaging. Manual checks are repetitive and easy to miss.

## Solution

This project reads a `sites.csv` monitoring list, extracts text from local HTML pages with CSS selectors, compares the current value with the previous value, and writes a clean CSV plus a readable text report.

The demo uses local HTML pages only, so it works reliably offline and does not scrape external websites.

## Features

- Reads monitored pages and selectors from `sites.csv`
- Cleans column names and trims text fields
- Removes fully empty rows
- Extracts text from local HTML pages with BeautifulSoup
- Compares current values against previous values
- Labels each check as `changed`, `unchanged`, or `error`
- Writes `sample_output/monitoring_results.csv`
- Writes `sample_output/report.txt`
- Includes demo checks for:
  - product price
  - product availability
  - service status
  - competitor headline
  - event date

## Tech Stack

- Python
- pandas
- BeautifulSoup4

## Install Dependencies

From this project folder, create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run the Script

```bash
python monitor_sites.py
```

The generated files are written to:

```text
sample_output/monitoring_results.csv
sample_output/report.txt
```

## Example Output

The included demo data produces:

- Total pages checked: 6
- Changed count: 4
- Unchanged count: 1
- Error count: 1

Example changed item:

```text
Online Store Product (product price): '$29.99' -> '$24.99'
```

## Screenshots

### Monitoring Results
![Monitoring Results](screenshots/monitoring-results.png)

### Report
![Report](screenshots/report.png)

## Example Use Case

A local retailer wants to monitor a product price, stock status, service page message, competitor homepage headline, and event date. The owner runs this script each morning and reviews a short report showing only what changed or failed.

## Possible Real-World Extensions

- Check live websites
- Send email notifications
- Send Slack or Telegram alerts
- Schedule daily checks
- Store historical results
- Add Playwright for JavaScript-heavy websites
