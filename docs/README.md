# Random Object Generator & Curated 1,240-Item Dataset Handbook

Welcome to the open-source handbook for concrete physical object prompts, unbiased client-side **Fisher-Yates shuffling**, classroom-safe vocabulary curation, and 4:3 still-life drawing reference workflows.

Every category count, schema field, and prompt recipe documented in this handbook powers the free, 100% client-side browser utility at **[Random Object Generator Online](https://randomobjectgeneratoronline.com/)** and is mirrored in MIT-licensed JSON & CSV format in **[FujieW/random-object-dataset](https://github.com/FujieW/random-object-dataset)**.

---

## Live Browser Workbenches Covered in This Handbook

All 7 dedicated modes run locally in desktop and mobile browsers (Chrome, Safari, Firefox, Edge, iPhone, iPad, Android, and school Chromebooks) with zero sign-up, zero server uploads, zero watermarks, and zero daily limits:

| Workbench Mode | Default Pool & Focus | Try Live (100% Local Browser) |
| :--- | :--- | :--- |
| **General Object Picker** | 1–24 concrete objects across all 16 categories, A–Z filter, Pin-to-Lock & 1200×675 PNG cards | [Random Object Generator](https://randomobjectgeneratoronline.com/) |
| **Draw Challenge + Ref Photos** | 3-object mashups, **52 built-in 4:3 still-life reference photos** (expanding toward 200), 24 art styles & 5/10/15m timer | [Random Objects to Draw](https://randomobjectgeneratoronline.com/random-objects-to-draw) |
| **Pictionary & Charades** | Easy / Medium / Hard difficulty badges, pass-the-phone **Hide Words** blur shield, 60s timer & team scoreboard | [Pictionary Word Generator](https://randomobjectgeneratoronline.com/pictionary-word-generator) |
| **Household & Scavenger Hunts** | 107 Everyday & Household items (default Count = 5) for Zoom hunts, apartment still-life & ESL drills | [Random Household Object Generator](https://randomobjectgeneratoronline.com/random-household-object-generator) |
| **Fiction & Tabletop RPG Props** | 137 Writing & RPG Props with 80 curated narrative hooks and rotating Story Quest frames | [Random Writing Prompt Objects](https://randomobjectgeneratoronline.com/random-writing-prompt-objects) |
| **Kids & ESL Classroom Mode** | 225 hand-vetted Classroom Safe (SFW) objects, A–Z phonics filter & Google Docs export | [Classroom Random Object Generator](https://randomobjectgeneratoronline.com/classroom-random-object-generator) |
| **Weird & Obscure Curiosities** | 103 Weird & Quirky physical oddities with 1-click jumps to Vintage & Fantasy relics | [Obscure Object Generator](https://randomobjectgeneratoronline.com/obscure-object-generator) |
| **Comparison & Licensing** | Feature matrix vs. legacy randomizers/chatbots + commercial & classroom reuse rights | [Compare Generators](https://randomobjectgeneratoronline.com/compare-random-object-generators) · [Commercial License](https://randomobjectgeneratoronline.com/license) |

---

## Why Concrete Physical Objects Only?

Most generic "random word" and "random noun" scripts pull straight from raw dictionaries and return un-drawable abstractions like *freedom*, *strategy*, or *patience*—or trademarked consumer brands that trigger classroom filters and commercial-use headaches.

This dataset enforces three strict curation rules across all **1,240 unique items**:

1. **Strictly tangible & visualizable** — Every item is a real physical object you can hold, sketch, spot in a scavenger hunt, place in a scene, or act out in Pictionary.
2. **Zero trademarked brands** — Generic, clean names (`Ceramic Mug`, `Tin Wind-Up Robot`, `Brass Compass`) safe for YouTube videos, published books, indie games, and K–12 worksheets.
3. **Classroom-safe (SFW)** — Audited for elementary classrooms, ESL classes, family game nights, and public livestreams.

---

## Zero-Upload Client-Side Architecture

Unlike server-backed randomizers or chat-based LLMs that repeat cliché items across turns, the browser engine runs deterministically inside local browser memory:

```text
Static JSON Shards (1,240 items) + /_d/objects/ref-photos (52+ 4:3 still-life photos)
                                     │
                                     ▼
            Client-Side Filter Pipeline (Category · Difficulty · A–Z · Ref-Only)
                                     │
                                     ▼
        Unbiased Fisher-Yates Shuffle + Persistent localStorage No-Repeats (rog_seen_v1)
                                     │
         ┌───────────────────────────┼───────────────────────────┐
         ▼                           ▼                           ▼
 Pin-to-Lock Rerolls       Copy / CSV / TXT / Share URL   Offline HTML5 Canvas PNG
 (Keep favorites fixed)    (Paste into Google Docs / AI)  (1200×675, zero watermark)
```

Visitors and school IT administrators can verify zero data uploads directly in the browser **DevTools Network tab**: once the static page and catalog shards load, clicking Generate, Pin, Copy, CSV/TXT export, or PNG download transmits zero user data to any server.

---

## All 16 Categories (Exact Counts)

Because many objects carry both a primary and secondary category tag, the **1,240 unique objects** produce **2,133 total category assignments**:

| Code | Category Name | Slug | Primary | Total Tagged | Typical Use Cases |
| :---: | :--- | :--- | ---: | ---: | :--- |
| `kd` | Classroom Safe (Kids) | `classroom-kids` | 80 | **225** | Elementary art warmups, ESL vocabulary, story circles |
| `dr` | Drawing & Sketch | `drawing` | 80 | **200** | Silhouette studies, texture contrasts, timed sketchbooks |
| `tr` | Travel & Transport | `travel` | 75 | **156** | Adventure props, expedition inventories, geography games |
| `vi` | Vintage & Antique | `vintage` | 75 | **150** | Period fiction, museum still-life studies, mystery clues |
| `na` | Nature & Outdoors | `nature` | 85 | **143** | Botanical illustration, camping themes, outdoor trivia |
| `of` | Office & School | `office` | 75 | **141** | Desk props, workplace icebreakers, classroom vocabulary |
| `wr` | Writing & RPG Props | `writing-rpg` | 75 | **137** | Fiction clues, D&D/tabletop loot, mystery hooks |
| `ki` | Kitchen & Food | `kitchen` | 85 | **124** | Cooking ESL drills, household hunts, still-life drawing |
| `cl` | Clothing & Accessories | `clothing` | 80 | **121** | Character costume design, everyday Pictionary nouns |
| `mu` | Music & Art | `music-art` | 75 | **117** | Studio subjects, musical instrument sketching |
| `ev` | Everyday & Household | `everyday` | 80 | **107** | Zoom scavenger hunts, home improv props, beginner ESL |
| `te` | Tech & Gadgets | `tech` | 75 | **107** | Modern desk scenes, product sketching, trivia |
| `to` | Tools & Hardware | `tools` | 75 | **106** | Mechanical drawing, workshop vocabulary, charades |
| `we` | Weird & Quirky | `weird` | 75 | **103** | Comedy improv, surreal mashups, obscure object games |
| `sp` | Sports & Games | `sports` | 75 | **102** | Action charades, Pictionary rounds, youth group games |
| `fa` | Fantasy & Sci-Fi | `fantasy` | 75 | **94** | Worldbuilding artifacts, RPG relics, concept art |

Next, explore the **[Drawing Prompts & 52 Still-Life Reference Photos Guide](drawing-prompts-and-reference-photos.md)** or the **[Pictionary Word Lists & Party Game Guide](pictionary-and-party-game-guide.md)**.
