from pathlib import Path

import pandas as pd
from bs4 import BeautifulSoup


BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "sites.csv"
OUTPUT_DIR = BASE_DIR / "sample_output"
RESULTS_FILE = OUTPUT_DIR / "monitoring_results.csv"
REPORT_FILE = OUTPUT_DIR / "report.txt"

OUTPUT_COLUMNS = [
    "site_id",
    "name",
    "url",
    "check_type",
    "selector",
    "previous_value",
    "current_value",
    "status",
    "note",
]


def clean_column_name(column_name):
    """Return a consistent snake_case column name."""
    return column_name.strip().lower().replace(" ", "_")


def read_sites(csv_path):
    sites = pd.read_csv(csv_path)
    sites.columns = [clean_column_name(column) for column in sites.columns]
    sites = sites.dropna(how="all").copy()

    cleaned_text = {
        column: sites[column].fillna("").astype(str).str.strip()
        for column in sites.columns
    }
    sites = sites.assign(**cleaned_text)

    return sites


def resolve_local_page(url):
    page_path = Path(url)
    if not page_path.is_absolute():
        page_path = BASE_DIR / page_path
    return page_path


def extract_current_value(url, selector):
    page_path = resolve_local_page(url)

    if not page_path.exists():
        return "", f"Page not found: {url}"

    html = page_path.read_text(encoding="utf-8")
    soup = BeautifulSoup(html, "html.parser")
    selected = soup.select_one(selector)

    if selected is None:
        return "", f"Selector not found: {selector}"

    current_value = " ".join(selected.get_text(" ", strip=True).split())
    return current_value, ""


def check_site(row):
    current_value, error_note = extract_current_value(row["url"], row["selector"])

    if error_note:
        status = "error"
        note = error_note
    elif current_value == row["previous_value"]:
        status = "unchanged"
        note = "Current value matches previous value."
    else:
        status = "changed"
        note = "Current value differs from previous value."

    return {
        "site_id": row["site_id"],
        "name": row["name"],
        "url": row["url"],
        "check_type": row["check_type"],
        "selector": row["selector"],
        "previous_value": row["previous_value"],
        "current_value": current_value,
        "status": status,
        "note": note,
    }


def monitor_sites():
    sites = read_sites(INPUT_FILE)
    results = pd.DataFrame([check_site(row) for _, row in sites.iterrows()])
    results = results.reindex(columns=OUTPUT_COLUMNS)

    OUTPUT_DIR.mkdir(exist_ok=True)
    results.to_csv(RESULTS_FILE, index=False)
    write_text_report(results)

    print(f"Monitoring results created: {RESULTS_FILE}")
    print(f"Text report created: {REPORT_FILE}")


def write_text_report(results):
    changed_items = results[results["status"] == "changed"]
    errors = results[results["status"] == "error"]

    lines = [
        "Website Monitoring Report",
        "=========================",
        "",
        f"Total pages checked: {len(results)}",
        f"Changed count: {(results['status'] == 'changed').sum()}",
        f"Unchanged count: {(results['status'] == 'unchanged').sum()}",
        f"Error count: {(results['status'] == 'error').sum()}",
        "",
        "Changed items:",
    ]

    if changed_items.empty:
        lines.append("- None")
    else:
        for _, item in changed_items.iterrows():
            lines.append(
                f"- {item['name']} ({item['check_type']}): "
                f"'{item['previous_value']}' -> '{item['current_value']}'"
            )

    lines.extend(["", "Errors:"])
    if errors.empty:
        lines.append("- None")
    else:
        for _, item in errors.iterrows():
            lines.append(f"- {item['name']}: {item['note']}")

    lines.extend(
        [
            "",
            "Generated files:",
            "- sample_output/monitoring_results.csv",
            "- sample_output/report.txt",
            "",
        ]
    )

    REPORT_FILE.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    monitor_sites()
