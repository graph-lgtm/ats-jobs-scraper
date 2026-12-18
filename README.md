# ATS Jobs Scraper: Greenhouse, Lever, Ashby & more

This Actor reads open positions from company career sites that run Greenhouse, Lever, Ashby, SmartRecruiters, Workable, Recruitee, BambooHR or Personio. Paste career page URLs (or `system:slug` entries such as `greenhouse:stripe`), mix any of the eight systems in one run, and get one normalized record per job.

It is built for recruiters, sales teams, job boards and researchers who track hiring at a known list of companies. Each row has title, location, department, employment type, remote flag, publication date, salary where published, the posting as text and HTML, and a `scrapedAt` timestamp. Data comes from each system's public job-board endpoints, so no login, API key or proxy is needed.

**Where it runs:** [https://apify.com/graphphd/ats-jobs-scraper](https://apify.com/graphphd/ats-jobs-scraper) on the Apify platform. **Price:** $1.50 per 1,000 jobs, plus $0.001 per run; the same on every Apify plan, and the free plan's monthly credit is enough for a first run. You pay for rows saved to the dataset, nothing else.

This repository holds ready-to-run examples for calling the Actor from Python, Node.js, curl and a schedule, plus example inputs and a redacted sample of the output. The Actor's own documentation (every field, FAQ, limits) is on the Store page.

## Quick start

1. Create a free Apify account and copy the API token from **Settings → API & Integrations**.
2. Put the token in the `APIFY_TOKEN` environment variable.
3. Run one of the examples. Each one reads [`input.example.json`](input.example.json), starts the Actor, waits for it to finish and prints the first rows.

**Python**

```bash
pip install apify-client
python examples/run.py
```

**Node.js**

```bash
cd examples && npm install
node run.mjs
```

**curl** (one call that runs the Actor and returns the dataset as CSV):

```bash
bash examples/run.sh
```

No code: open the [Store page](https://apify.com/graphphd/ats-jobs-scraper), paste the same input into the form and press **Start**. The results appear under **Storage → Dataset**, downloadable as JSON, CSV or Excel.

## Example input

```json
{
  "boards": [
    "https://boards.greenhouse.io/stripe",
    "https://jobs.ashbyhq.com/notion",
    "lever:spotify"
  ],
  "includeDescription": false,
  "locations": [
    "Remote"
  ],
  "postedWithinDays": 30,
  "maxJobsPerBoard": 50,
  "maxResults": 150
}
```

### Input fields

| Field | Type | Default | What it does |
|---|---|---|---|
| `boards` (required) | list | prefilled: `["https://boards.greenhouse.io/stripe", "https://jobs.ashbyh` | Career page URLs (boards.greenhouse.io/stripe, jobs.lever.co/..., jobs.ashbyhq.com/notion, careers.smartrecruiters.com/Visa, apply.workable.com/deel, company.recruitee.com, company.bamboohr.com, company.jobs.personio.de) or ats:slug, e.g. greenhouse:stripe. |
| `atsHint` | choice | `"auto"` | Used when an entry is just a slug without URL. |
| `titleKeywords` | list |  | Keep only jobs whose title contains one of these (case-insensitive). |
| `excludeKeywords` | list |  | Drop jobs whose title contains any of these, e.g. Senior, Intern, Manager (case-insensitive). |
| `locations` | list |  | Keep only jobs whose location contains one of these, e.g. London, Germany, Remote, New York (case-insensitive, matched against every listed office). |
| `remoteOnly` | boolean | `false` | Keep only postings marked as remote. |
| `postedWithinDays` | integer | `0` | Keep only jobs published in the last N days. 0 = no date filter. |
| `employmentTypes` | list |  | Keep only jobs whose employment type contains one of these, e.g. Full-time, Contract, Intern (matched against the text the ATS publishes; Greenhouse publishes none). |
| `departments` | list |  | Keep only jobs whose department or team contains one of these, e.g. Engineering, Sales. |
| `onlyNew` | boolean | `false` | Remember the jobs you already received and save only the ones not seen before. |
| `stateName` | string |  | Optional. Separate onlyNew memories for different schedules or filter sets, e.g. backend-eu. |
| `includeDescription` | boolean | `true` | Plain text and HTML. For SmartRecruiters, Workable and BambooHR this costs one extra request per job. |
| `maxJobsPerBoard` | integer | `5000` | Cap per job board; the oldest postings beyond it are skipped. |
| `maxResults` | integer | `10000` | You pay per job saved. |

`proxyConfiguration` (Apify Proxy settings) is also accepted; the Store page says when it helps.

## Only new rows on every run

Switch on `onlyNew` and give the watch a `stateName`. The Actor remembers what it already delivered under that name and the next run saves only rows it has not seen before, so a daily schedule produces a clean stream of new jobs without duplicates. Skipped rows are not charged. The second example input does exactly that:

```json
{
  "boards": [
    "https://boards.greenhouse.io/stripe",
    "https://jobs.ashbyhq.com/notion",
    "lever:spotify"
  ],
  "includeDescription": false,
  "locations": [
    "Remote"
  ],
  "postedWithinDays": 30,
  "maxJobsPerBoard": 50,
  "maxResults": 150,
  "onlyNew": true,
  "stateName": "my-job-watch"
}
```

To start over, run with a new `stateName`.

## Output

One row per job. Fields in the sample: `ats`, `company`, `department`, `employmentType`, `id`, `location`, `locations`, `postedDaysAgo`, `publishedAt`, `remote`, `requisitionId`, `scrapedAt`, `title`, `updatedAt`, `url`, `workplaceType`.

[`output.sample.json`](output.sample.json) holds a few real rows from a recent run, with personal fields blanked and long texts shortened.

**Full sample dataset:** [Tech job postings with full descriptions from 47 company career pages (December 2026)](https://huggingface.co/datasets/wferewrgg/ats-jobs-tech-companies-2026-12) on Hugging Face: 5,317 postings with descriptions, salary ranges where published, and the input that produced them in the dataset card. Open it in the Hugging Face viewer to see every column at scale before you run anything.

## Run it on a schedule

In Apify Console open the Actor, choose **Schedules**, pick the interval and save the input. Add a webhook or an integration (Slack, email, Google Sheets, Make, Zapier, n8n) under **Integrations** to get the new rows where you work. The [Apify integrations docs](https://docs.apify.com/platform/integrations) list the options.

## Notes

- Source: the public job boards and APIs of Greenhouse, Lever, Ashby, SmartRecruiters, Workable, Recruitee, BambooHR and Personio. Use the data in line with the source's terms and the law that applies to you.
- Questions and problems: open an issue in this repository or use the **Issues** tab on the Store page.
- More Actors by the same author: [github.com/graph-lgtm](https://github.com/graph-lgtm) and [apify.com/graphphd](https://apify.com/graphphd).

## License

The examples in this repository are MIT licensed. The Actor itself runs on Apify and is not part of this repository.
