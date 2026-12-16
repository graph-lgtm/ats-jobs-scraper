"""Run the ATS Jobs Scraper: Greenhouse, Lever, Ashby & more Actor on Apify and print the first rows.

    pip install apify-client
    set APIFY_TOKEN (Windows) / export APIFY_TOKEN=... (macOS, Linux)
    python examples/run.py
"""
import json
import os
import pathlib

from apify_client import ApifyClient

ACTOR = "graphphd/ats-jobs-scraper"
INPUT_FILE = pathlib.Path(__file__).resolve().parent.parent / "input.example.json"

client = ApifyClient(os.environ["APIFY_TOKEN"])
run_input = json.loads(INPUT_FILE.read_text("utf-8"))

run = client.actor(ACTOR).call(run_input=run_input)
print("run", run["id"], "finished with status", run["status"])

dataset = client.dataset(run["defaultDatasetId"])
items = dataset.list_items().items
print(len(items), "rows")
for row in items[:5]:
    print(json.dumps(row, ensure_ascii=False)[:300])

# The same rows as CSV (also JSON, XLSX, XML):
csv_bytes = dataset.get_items_as_bytes(item_format="csv")
pathlib.Path("results.csv").write_bytes(csv_bytes)
print("saved results.csv")
