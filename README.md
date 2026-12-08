# Random Object Dataset (1,240 Curated SFW Everyday Objects)

An open, MIT-licensed **JSON & CSV dataset of 1,240 curated, brand-free, classroom-safe physical objects** across **16 categories** (2,133 primary + secondary category assignments), complete with difficulty ratings, visual cues for sketching, and short story hooks—plus zero-dependency Python & Node.js Fisher-Yates pickers and a full GitBook handbook.

Built to power the 100% client-side browser tool at **[Random Object Generator Online](https://randomobjectgeneratoronline.com/)**.

---

## Try It Live in Your Browser (7 Dedicated Modes)

No install, no sign-up, zero server uploads, and zero watermarks (works on desktop, iPhone, iPad, Android, and school Chromebooks):

- **[Random Object Generator](https://randomobjectgeneratoronline.com/)** — General 1–24 object picker across 16 categories with A–Z filter, Pin-to-Lock individual cards, persistent `localStorage` No Repeats, Copy + Category & Details, Share URL, CSV/TXT export, and watermark-free 1200×675 HTML5 Canvas PNG challenge cards.
- **[Random Objects to Draw](https://randomobjectgeneratoronline.com/random-objects-to-draw)** — Drawing-mode workbench featuring **52 built-in 4:3 still-life reference photos** (clickable zoom lightbox + `With Ref Photos (52)` filter, expanding toward 200 photos), 1-click Wikimedia Commons lookup for all remaining items, 24 art style modifiers, and a 5/10/15-minute sketch timer.
- **[Pictionary Word Generator](https://randomobjectgeneratoronline.com/pictionary-word-generator)** — Party & classroom mode with Easy / Medium / Hard difficulty filters, pass-the-phone **Hide Words** blur shield, 60-second timer, and Team A vs. Team B scoreboard.
- **[Random Household Object Generator](https://randomobjectgeneratoronline.com/random-household-object-generator)** — Preloaded to 107 Everyday & Household items (default Count = 5) for Zoom scavenger hunts, ESL home vocabulary drills, and improv props.
- **[Random Writing Prompt Objects](https://randomobjectgeneratoronline.com/random-writing-prompt-objects)** — Preloaded to 137 Writing & RPG Props with 80 curated narrative hooks and rotating Story Quest frames for fiction writers and D&D/tabletop GMs.
- **[Classroom Random Object Generator](https://randomobjectgeneratoronline.com/classroom-random-object-generator)** — Preloaded to 225 hand-vetted Classroom Safe (Kids) items with A–Z phonics filters and Google Docs export for zero-login school Chromebooks and iPads.
- **[Obscure Object Generator](https://randomobjectgeneratoronline.com/obscure-object-generator)** — Preloaded to 103 Weird & Quirky physical curiosities with 1-click jumps to Vintage & Antique and Fantasy & Sci-Fi oddities.

### Reference, Comparison & Documentation

- **[Compare Random Object Generators](https://randomobjectgeneratoronline.com/compare-random-object-generators)** — Side-by-side comparison vs. legacy randomizers and AI chatbots.
- **[Commercial & Classroom License](https://randomobjectgeneratoronline.com/license)** — Explicit reuse rights for YouTube, classrooms, books, games, and tabletop RPGs.
- **Full Handbook (GitBook)**: [faddei-tools.gitbook.io/random-object-generator](https://faddei-tools.gitbook.io/random-object-generator/) — complete drawing reference guide, Pictionary rules, classroom ESL drills, Tool-to-AI workflow, and schema reference (source in [`docs/SUMMARY.md`](docs/SUMMARY.md) & [`gitbook-docs.yaml`](gitbook-docs.yaml)).

---

## Dataset Highlights

- **1,240 unique concrete physical objects** — zero abstract nouns (no *"freedom"* or *"strategy"*), zero duplicates, zero trademarked consumer brands.
- **Classroom-safe (SFW)** — audited for schools, ESL vocabulary drills, family Pictionary, improv theater, and art workshops.
- **Rich metadata per object**:
  - `id`: stable lowercase kebab-case slug (e.g. `ceramic-mug`)
  - `name`: clean English display name (e.g. `Ceramic Mug`)
  - `category` & `secondary_category`: primary + cross-tagged category slugs
  - `difficulty`: `easy`, `medium`, or `hard` (for drawing & party guessing)
  - `visual_cue`: concise silhouette/material hint for artists (e.g. `Cylindrical · Glossy glaze`)
  - `story_hook`: one-sentence narrative spark for creative writing & tabletop RPG props

---

## Categories (16)

| Category | Slug | Code | Primary Items | Total Tagged (Primary + Secondary) | Examples |
| --- | --- | :---: | ---: | ---: | --- |
| Classroom Safe (Kids) | `classroom-kids` | `kd` | 80 | 225 | Teddy Bear, Wooden Building Blocks, Toy Train, Dollhouse |
| Drawing & Sketch | `drawing` | `dr` | 80 | 200 | Glass Hourglass, Origami Crane, Ceramic Teapot, Sculpted Bust |
| Travel & Transport | `travel` | `tr` | 75 | 156 | Rolling Suitcase, Passport Holder, Luggage Tag, Brass Compass |
| Vintage & Antique | `vintage` | `vi` | 75 | 150 | Vintage Typewriter, Rotary Telephone, Gramophone, Brass Spyglass |
| Nature & Outdoors | `nature` | `na` | 85 | 143 | Pinecone, Acorn, Maple Leaf, River Pebble |
| Office & School | `office` | `of` | 75 | 141 | Stapler, Paperclip, Fountain Pen, Mechanical Pencil |
| Writing & RPG Props | `writing-rpg` | `wr` | 75 | 137 | Torn Map Fragment, Locked Diary, Sealed Envelope, Cipher Wheel |
| Kitchen & Food | `kitchen` | `ki` | 85 | 124 | Cast Iron Skillet, Wooden Spoon, Wire Whisk, Rolling Pin |
| Clothing & Accessories | `clothing` | `cl` | 80 | 121 | Baseball Cap, Knit Beanie, Sun Hat, Winter Scarf |
| Music & Art | `music-art` | `mu` | 75 | 117 | Acoustic Guitar, Ukulele, Violin, Harmonica |
| Everyday & Household | `everyday` | `ev` | 80 | 107 | Table Lamp, Ceramic Mug, Throw Pillow, Wall Clock |
| Tech & Gadgets | `tech` | `te` | 75 | 107 | Smartphone, Laptop Computer, Mechanical Keyboard, USB Flash Drive |
| Tools & Hardware | `tools` | `to` | 75 | 106 | Claw Hammer, Rubber Mallet, Adjustable Wrench, Socket Ratchet |
| Weird & Quirky | `weird` | `we` | 75 | 103 | Rubber Duck, Disco Ball, Lava Lamp, Plasma Globe |
| Sports & Games | `sports` | `sp` | 75 | 102 | Soccer Ball, Basketball, Tennis Racket, Bowling Pin |
| Fantasy & Sci-Fi | `fantasy` | `fa` | 75 | 94 | Crystal Ball, Spellbook Tome, Potion Vial, Rune Stone |

---

## Repository Structure

```text
.
├── data/
│   ├── objects.json                         # Full 1,240-object catalog with metadata
│   ├── objects.csv                          # Flat UTF-8 CSV for spreadsheets, Python, and R
│   └── categories.json                      # Summary metadata and counts for all 16 categories
├── docs/                                    # GitBook Handbook source
│   ├── README.md                            # Overview & client-side architecture
│   ├── SUMMARY.md                           # GitBook sidebar table of contents
│   ├── drawing-prompts-and-reference-photos.md
│   ├── pictionary-and-party-game-guide.md
│   ├── classroom-and-esl-teaching-guide.md
│   ├── writing-prompts-rpg-and-obscure-objects.md
│   └── dataset-schema-cli-and-license.md
├── examples/
│   └── fisher-yates-picker.mjs              # Zero-dependency Node.js ES module picker
├── scripts/
│   └── pick_objects.py                      # Zero-dependency Python 3 CLI picker
├── gitbook-docs.yaml                        # GitBook Git Sync configuration
├── LICENSE                                  # MIT License
└── README.md
```

---

## Quick Start

### Python CLI (Zero Dependencies)

```bash
# Pick 5 random drawing prompts
python3 scripts/pick_objects.py --category drawing --count 5

# Pick 3 easy classroom-safe objects starting with the letter "T"
python3 scripts/pick_objects.py --category classroom-kids --difficulty easy --letter t --count 3

# Export 10 writing/RPG props as JSON with a reproducible seed
python3 scripts/pick_objects.py --category writing-rpg --count 10 --seed 42 --format json
```

### Node.js ES Module (Zero Dependencies)

```bash
# Pick 3 unbiased random objects using Fisher-Yates shuffle
node examples/fisher-yates-picker.mjs --category drawing --count 3

# Export 5 weird & quirky curiosities as JSON
node examples/fisher-yates-picker.mjs --category weird --count 5 --format json
```

### Sample JSON Record

```json
{
  "id": "ceramic-mug",
  "name": "Ceramic Mug",
  "category": "everyday",
  "category_code": "ev",
  "category_name": "Everyday & Household",
  "secondary_category": "kitchen",
  "icon": "☕",
  "difficulty": "easy",
  "visual_cue": "Cylindrical · Glossy glaze",
  "story_hook": "Someone left a handwritten sticky note tucked underneath it."
}
```

---

## License

Released under the [MIT License](LICENSE). Use the dataset freely in personal, classroom, creative, and commercial projects.
