#!/usr/bin/env node
/**
 * Zero-dependency unbiased Fisher-Yates picker for the 1,240-item Random Object Dataset.
 * Interactive web workbench (with 52+ 4:3 still-life reference photos, Pin-to-Lock,
 * Pictionary Hide Words blur & PNG challenge cards): https://randomobjectgeneratoronline.com/
 */

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const DATA_PATH = path.resolve(__dirname, "..", "data", "objects.json");

function parseArgs(argv) {
  const opts = { category: "all", difficulty: "all", letter: null, count: 3, format: "text" };
  for (let i = 0; i < argv.length; i++) {
    const arg = argv[i];
    const next = argv[i + 1];
    if ((arg === "-c" || arg === "--category") && next) { opts.category = next.toLowerCase(); i++; }
    else if ((arg === "-d" || arg === "--difficulty") && next) { opts.difficulty = next.toLowerCase(); i++; }
    else if ((arg === "-l" || arg === "--letter") && next) { opts.letter = next.toLowerCase()[0]; i++; }
    else if ((arg === "-n" || arg === "--count") && next) { opts.count = Math.max(1, Number(next) || 3); i++; }
    else if ((arg === "-f" || arg === "--format") && next) { opts.format = next.toLowerCase(); i++; }
  }
  return opts;
}

function fisherYatesShuffle(arr) {
  const copy = arr.slice();
  for (let i = copy.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  return copy;
}

const opts = parseArgs(process.argv.slice(2));
const { items } = JSON.parse(fs.readFileSync(DATA_PATH, "utf8"));

const pool = items.filter((item) => {
  if (opts.category !== "all") {
    const matchCat =
      item.category === opts.category ||
      item.category_code === opts.category ||
      item.secondary_category === opts.category;
    if (!matchCat) return false;
  }
  if (opts.difficulty !== "all" && item.difficulty !== opts.difficulty) return false;
  if (opts.letter && !item.name.toLowerCase().startsWith(opts.letter)) return false;
  return true;
});

const picked = fisherYatesShuffle(pool).slice(0, Math.min(opts.count, pool.length));

if (opts.format === "json") {
  console.log(JSON.stringify(picked, null, 2));
} else {
  picked.forEach((item, idx) => {
    console.log(`${idx + 1}. ${item.name} [${item.category_name} · ${item.difficulty}] — ${item.visual_cue}`);
  });
}
