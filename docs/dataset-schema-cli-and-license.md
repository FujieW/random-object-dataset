# Dataset Schema, Zero-Dependency CLI, Comparison & Commercial License

This page documents the exact JSON/CSV schema in **[FujieW/random-object-dataset](https://github.com/FujieW/random-object-dataset)**, runnable Python & Node.js examples, how **[Random Object Generator Online](https://randomobjectgeneratoronline.com/)** compares to legacy randomizers, and commercial/classroom reuse rights.

---

## 1. JSON & CSV Schema Specification

All 1,240 curated objects live in `data/objects.json` (structured JSON) and `data/objects.csv` (flat UTF-8 CSV). Category totals and examples live in `data/categories.json`.

### Record Fields (`data/objects.json`)

| Field | Type | Description | Example |
| :--- | :--- | :--- | :--- |
| `id` | `string` | Stable lowercase kebab-case slug | `"ceramic-mug"` |
| `name` | `string` | Brand-free English display name | `"Ceramic Mug"` |
| `category` | `string` | Primary category slug | `"everyday"` |
| `category_code` | `string` | 2-letter category code (`ev`, `dr`, `kd`, etc.) | `"ev"` |
| `category_name` | `string` | Human-readable primary category label | `"Everyday & Household"` |
| `secondary_category` | `string \| null` | Optional cross-tagged secondary category slug | `"kitchen"` |
| `icon` | `string` | Single Unicode emoji glyph | `"☕"` |
| `difficulty` | `"easy" \| "medium" \| "hard"` | Visual sketching & Pictionary difficulty tier | `"easy"` |
| `visual_cue` | `string` | Concise silhouette/material prompt for artists | `"Cylindrical · Glossy glaze"` |
| `story_hook` | `string` | Short narrative spark for fiction & RPG scenes | `"Someone left a handwritten sticky note tucked underneath it."` |

---

## 2. Runnable CLI Examples (Zero Third-Party Dependencies)

### Python 3 (`scripts/pick_objects.py`)

```bash
# Pick 5 random drawing prompts
python3 scripts/pick_objects.py --category drawing --count 5

# Pick 3 easy classroom-safe objects starting with the letter "T"
python3 scripts/pick_objects.py --category classroom-kids --difficulty easy --letter t --count 3

# Export 10 writing/RPG props as JSON with a reproducible seed
python3 scripts/pick_objects.py --category writing-rpg --count 10 --seed 42 --format json
```

### Node.js ES Module (`examples/fisher-yates-picker.mjs`)

```bash
# Pick 3 unbiased random objects using Fisher-Yates shuffle
node examples/fisher-yates-picker.mjs --category drawing --count 3

# Filter by difficulty and starting letter
node examples/fisher-yates-picker.mjs --category classroom-kids --difficulty easy --letter c --count 4
```

---

## 3. Feature Comparison vs. Legacy Randomizers & AI Chatbots

For the complete side-by-side matrix, see **[Compare Random Object Generators](https://randomobjectgeneratoronline.com/compare-random-object-generators)**.

| Capability | Random Object Generator Online | Typical Legacy Randomizer | Asking an AI Chatbot |
| :--- | :---: | :---: | :---: |
| Strictly tangible physical objects (0 abstract nouns) | **1,240 curated** | Mixed nouns | Unpredictable |
| Unbiased Fisher-Yates + persistent No Repeats | **Yes (`localStorage`)** | Resets on reload | Repeats clichés |
| Built-in 4:3 still-life reference photos | **52+ (growing to 200)** | Rare or stock clutter | No live card UI |
| Pin-to-Lock individual cards & reroll rest | **Yes** | Rare | Manual reprompting |
| Pictionary **Hide Words** blur + 60s timer + scoreboard | **Yes** | No | No |
| Watermark-free 1200×675 PNG Challenge Card export | **Yes (HTML5 Canvas)** | No | No |
| Zero sign-up, zero ads, verifiable zero uploads | **Yes (100% client-side)** | Ad-heavy / trackers | Account + cloud logs |

---

## 4. Commercial & Classroom License Summary

Full reuse terms are published at **[Commercial & Classroom License](https://randomobjectgeneratoronline.com/license)**.

* **Open Dataset & Code (`FujieW/random-object-dataset`)**: Released under the **MIT License** (`LICENSE`).
* **Generated Web Outputs (Lists, CSV/TXT Exports, Watermark-Free 1200×675 PNG Cards)**: Free without attribution for personal projects, K–12 & university classrooms, ESL worksheets, Google Docs/Slides handouts, monetized YouTube/TikTok/Twitch videos, published novels/comics, podcasts, indie games, and tabletop RPG modules.
* **Website Asset Boundaries**: Please do not bulk-scrape, clone, or redistribute the full web app source code or raw curated reference photograph pack as a competing generator or stock photo bundle.
* **Contact**: `contact@randomobjectgeneratoronline.com`
