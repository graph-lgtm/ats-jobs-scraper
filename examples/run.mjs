// Run the ATS Jobs Scraper: Greenhouse, Lever, Ashby & more Actor on Apify and print the first rows.
//   cd examples && npm install
//   APIFY_TOKEN=... node run.mjs
import fs from "node:fs";
import { ApifyClient } from "apify-client";

const ACTOR = "graphphd/ats-jobs-scraper";
const input = JSON.parse(fs.readFileSync(new URL("../input.example.json", import.meta.url), "utf8"));

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor(ACTOR).call(input);
console.log("run", run.id, "finished with status", run.status);

const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items.length, "rows");
console.log(items.slice(0, 3));
