# Random Object Dataset (1,240 Curated SFW Everyday Objects)

An open, MIT-licensed **JSON & CSV dataset of 1,240 curated, classroom-safe everyday objects** across **16 categories** (2,133 primary + secondary category assignments), complete with difficulty ratings, visual cues for sketching, and short story hooks—plus a zero-dependency Python CLI picker.

Built to power the free browser tool at **[Random Object Generator Online](https://randomobjectgeneratoronline.com/)**.

---

## Try It Live in Your Browser

No install or sign-up required:

- **[Random Object Generator](https://randomobjectgeneratoronline.com/)** — Generate 1–24 objects at once with 16 category filters, A–Z letter filter, Pin-to-Lock individual cards, persistent No-Repeats mode across page reloads, Copy + Category & Details, Share URL, CSV/TXT export, and 1200×675 PNG challenge cards.
- **[Random Objects to Draw](https://randomobjectgeneratoronline.com/random-objects-to-draw)** — Drawing-mode workbench with visual shape/texture cues, silhouette prompts, and 10 one-click sketch challenges.
- **[Pictionary Word Generator](https://randomobjectgeneratoronline.com/pictionary-word-generator)** — Single-card party mode with Easy / Medium / Hard difficulty badges, themed packs, and a built-in countdown timer.

---

## Dataset Highlights

- **1,240 unique concrete objects** — zero abstract filler words, zero duplicates, zero trademarked brand names.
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

| Category | Slug | Primary Items | Total Tagged (Primary + Secondary) | Examples |
| --- | --- | ---: | ---: | --- |
| Everyday & Household | `everyday` | 80 | 107 | Table Lamp, Ceramic Mug, Throw Pillow, Wall Clock |
| Drawing & Sketch | `drawing` | 80 | 200 | Glass Hourglass, Origami Crane, Ceramic Teapot, Antique Lantern |
| Kitchen & Food | `kitchen` | 85 | 124 | Cast Iron Skillet, Wooden Spoon, Wire Whisk, Rolling Pin |
| Office & School | `office` | 75 | 141 | Stapler, Paperclip, Fountain Pen, Mechanical Pencil |
| Nature & Outdoors | `nature` | 85 | 143 | Pinecone, Acorn, Maple Leaf, River Pebble |
| Tech & Gadgets | `tech` | 75 | 107 | Smartphone, Laptop Computer, Mechanical Keyboard, USB Flash Drive |
| Clothing & Accessories | `clothing` | 80 | 121 | Baseball Cap, Knit Beanie, Sun Hat, Winter Scarf |
| Travel & Transport | `travel` | 75 | 156 | Rolling Suitcase, Passport Holder, Luggage Tag, Brass Compass |
| Sports & Games | `sports` | 75 | 102 | Soccer Ball, Basketball, Tennis Racket, Bowling Pin |
| Music & Art | `music-art` | 75 | 117 | Acoustic Guitar, Ukulele, Violin, Harmonica |
| Tools & Hardware | `tools` | 75 | 106 | Claw Hammer, Rubber Mallet, Adjustable Wrench, Socket Ratchet |
| Vintage & Antique | `vintage` | 75 | 150 | Vintage Typewriter, Rotary Telephone, Gramophone, Brass Spyglass |
| Fantasy & Sci-Fi | `fantasy` | 75 | 94 | Crystal Ball, Spellbook Tome, Potion Vial, Rune Stone |
| Weird & Quirky | `weird` | 75 | 103 | Rubber Duck, Disco Ball, Lava Lamp, Plasma Globe |
| Classroom Safe (Kids) | `classroom-kids` | 80 | 225 | Teddy Bear, Wooden Building Blocks, Toy Train, Dollhouse |
| Writing & RPG Props | `writing-rpg` | 75 | 137 | Torn Map Fragment, Locked Diary, Sealed Envelope, Cipher Wheel |

---

## Repository Structure

```text
.
├── data/
│   ├── objects.json       # Full 1,240-object catalog with metadata
│   ├── objects.csv        # Flat UTF-8 CSV for spreadsheets, Python, and R
│   └── categories.json    # Summary metadata and counts for all 16 categories
├── scripts/
│   └── pick_objects.py    # Zero-dependency Python 3 CLI random object picker
├── LICENSE                # MIT License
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

### JavaScript / Node.js

```js
import fs from "node:fs";

const { items } = JSON.parse(fs.readFileSync("data/objects.json", "utf8"));
const drawingPool = items.filter(
  (o) => o.category === "drawing" || o.secondary_category === "drawing"
);
const pick = drawingPool[Math.floor(Math.random() * drawingPool.length)];
console.log(`${pick.name} — ${pick.visual_cue}`);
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

Released under the [MIT License](LICENSE). Attribution back to [Random Object Generator Online](https://randomobjectgeneratoronline.com/) is appreciated when using the dataset in public tools, games, or tutorials.
