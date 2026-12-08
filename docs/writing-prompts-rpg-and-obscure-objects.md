# Writing Props, Tabletop RPG & Obscure Curiosities Guide

Great scenes and memorable tabletop RPG encounters rarely start from generic abstractions—they start from a specific physical prop sitting on a table (*a cracked porcelain teacup*, *a brass cipher wheel*, *a torn map fragment* with an unfamiliar seal).

This guide covers two specialized creative workbenches powered by this dataset:
* **[Random Writing Prompt Objects](https://randomobjectgeneratoronline.com/random-writing-prompt-objects)** — Preloaded to **137 Writing & RPG Props** (`wr`) with **80 category-tailored narrative hooks** and rotating Story Quest mission frames.
* **[Obscure Object Generator](https://randomobjectgeneratoronline.com/obscure-object-generator)** — Preloaded to **103 Weird & Quirky** (`we`) physical curiosities with one-click switching to **150 Vintage & Antique** (`vi`) and **94 Fantasy & Sci-Fi** (`fa`) oddities.

---

## The "Tool-to-AI" Workflow (Why Not Just Ask ChatGPT for Random Objects?)

When you ask an LLM directly for "5 random objects for a story," statistical mode collapse causes it to repeat the same small cluster of clichés (*rusty key*, *pocket watch*, *leather journal*, *compass*) across sessions.

The higher-leverage workflow separates **unbiased randomness** from **narrative expansion**:

1. **Roll genuinely unbiased props locally**: Open **[Random Writing Prompt Objects](https://randomobjectgeneratoronline.com/random-writing-prompt-objects)** or **[Obscure Object Generator](https://randomobjectgeneratoronline.com/obscure-object-generator)**, where a client-side **Fisher-Yates shuffle** + persistent `localStorage` (`rog_seen_v1`) guarantees zero repeats across page reloads.
2. **Pin & refine your triad**: Lock 1 or 2 props that spark chemistry using **Pin-to-Lock** and reroll the third slot until the contrast feels surprising (e.g., *Ceramic Fish Pitcher* + *Wax Seal Stamp* + *Plasma Globe*).
3. **Copy structured details into ChatGPT or Claude**: Click **Copy + Category & Details** (formatted cleanly as `1. Brass Compass — Travel & Transport — Hinged lid · Cardinal rose`) and paste that exact list into your AI assistant with a focused prompt:

```text
Write a 3-scene mystery outline (or D&D tavern encounter table) that connects
these exact 3 physical objects as essential plot clues. Do not swap them out:

1. Ceramic Fish Pitcher — Weird & Quirky — Glazed spout · Gurgling pour
2. Wax Seal Stamp — Vintage & Antique — Engraved crest · Turned handle
3. Torn Map Fragment — Writing & RPG Props — Ragged coastline · Ink smudge
```

---

## Tabletop RPG (D&D / Call of Cthulhu / Blades in the Dark) Loot & Clue Presets

| Campaign Genre | Recommended Category Pool | Sample Roll Strategy |
| :--- | :--- | :--- |
| **Fantasy Dungeon & Tavern** | `Writing & RPG Props` (137) + `Fantasy & Sci-Fi` (94) | Roll 3 items: 1 mundane pocket item, 1 contested relic, 1 red herring |
| **1920s Noir / Cosmic Mystery** | `Vintage & Antique` (150) + `Office & School` (141) | Pin 1 antique focal clue, roll 2 everyday desk objects as crime-scene details |
| **Surreal Comedy / Improv Theater** | `Weird & Quirky` (103) via **[Obscure Object Generator](https://randomobjectgeneratoronline.com/obscure-object-generator)** | Roll 3 weird curiosities; players must justify why all 3 are in the same suitcase |
| **Post-Apocalyptic / Survival** | `Tools & Hardware` (106) + `Travel & Transport` (156) | Roll 5 scavenger salvage finds per explored ruin |

---

## Local CLI & JSON Examples for Worldbuilders

```bash
# Roll 5 tabletop RPG clues with story hooks in JSON format
python3 scripts/pick_objects.py --category writing-rpg --count 5 --format json

# Roll 3 obscure curiosities for improv or surreal illustration
python3 scripts/pick_objects.py --category weird --count 3
```
