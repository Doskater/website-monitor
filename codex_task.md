# Project: Website Monitor

Build a small portfolio project that demonstrates web automation and website change monitoring.

Goal:
Create a Python command-line tool that reads a list of websites/pages from a CSV file, extracts selected content from each page, compares it with a previous value, and generates a monitoring report.

This is a portfolio demo for small business web automation. Do not depend on live external websites. Use local demo HTML pages so the project works reliably offline.

Tech requirements:
- Use Python.
- Use pandas.
- Use BeautifulSoup4 for HTML parsing.
- No external APIs.
- No database.
- No browser automation needed in this version.
- Keep the project simple, clean, and easy to run from the command line.

Input file:
- sites.csv

Input columns:
- site_id
- name
- url
- selector
- check_type
- previous_value

The input CSV should include demo monitoring examples:
- product price check
- product availability check
- service status check
- competitor headline check
- event date check

Use local files as URLs, for example:
- demo_pages/product.html
- demo_pages/status.html
- demo_pages/competitor.html
- demo_pages/event.html

Script requirements:
Create a script called monitor_sites.py that:

1. Reads sites.csv.
2. Cleans column names:
   - strip spaces
   - lowercase
   - replace spaces with underscores
3. Removes fully empty rows.
4. Strips extra spaces from all text fields.
5. Opens each local HTML page listed in the url column.
6. Uses the CSS selector from the selector column to extract current text.
7. Compares current_value with previous_value.
8. Assigns status:
   - changed if current_value is different from previous_value
   - unchanged if current_value is the same as previous_value
   - error if the page or selector cannot be read
9. Saves output to sample_output/monitoring_results.csv with columns:
   - site_id
   - name
   - url
   - check_type
   - selector
   - previous_value
   - current_value
   - status
   - note
10. Generates sample_output/report.txt with:
   - total pages checked
   - changed count
   - unchanged count
   - error count
   - list of changed items
   - list of errors if any

Demo HTML pages:
Create a demo_pages folder with realistic simple HTML pages:
- product.html
- status.html
- competitor.html
- event.html

Each page should include elements with IDs or classes that match the selectors in sites.csv.

Project files:
- monitor_sites.py
- sites.csv
- requirements.txt
- README.md
- demo_pages/product.html
- demo_pages/status.html
- demo_pages/competitor.html
- demo_pages/event.html
- sample_output/monitoring_results.csv
- sample_output/report.txt

README should include:
- project overview
- business problem
- solution
- features
- tech stack
- how to install dependencies
- how to run the script
- example output
- screenshots section with placeholder image links:
  - screenshots/monitoring-results.png
  - screenshots/report.png
- possible real-world extensions:
  - check live websites
  - send email notifications
  - send Slack/Telegram alerts
  - schedule daily checks
  - store historical results
  - add Playwright for JavaScript-heavy websites

Also create:
- .gitignore for Python, .venv, __pycache__, .DS_Store, and local generated files if needed.
- screenshots folder with .gitkeep.

Important:
- Do not scrape external websites in this demo.
- Use safe local demo pages only.
- Make the project portfolio-ready.
- After creating the project, run the script once and place example outputs in sample_output/.
