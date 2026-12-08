# Drawing Prompts & 52 Still-Life Reference Photos Guide

Text-only drawing prompt generators force artists to open a second browser tab just to see the proportions, reflections, or surface details of an object. The dedicated **[Random Objects to Draw](https://randomobjectgeneratoronline.com/random-objects-to-draw)** workbench solves this by pairing curated tangible objects with **built-in 4:3 still-life reference photos**, visual cues, art style modifiers, and an integrated sketch timer.

---

## Core Drawing Workbench Features

* **52 Built-In 4:3 Still-Life Reference Photos**: Curated, brand-free `640×480` (4:3) studio and CC0/Public Domain museum reference photographs rendered directly inside prompt cards with a clickable zoom lightbox.
* **One-Click `With Ref Photos (52)` Filter**: Filter rolls exclusively to objects that already include built-in still-life photography, or browse the curated `#reference-gallery` and click **Sketch in Workbench** to load any subject directly into your canvas prompt.
* **1-Click Wikimedia Commons Lookup (`Ref ↗`)**: Every remaining item across the 1,240-object catalog includes an instant Wikimedia Commons reference search link while the built-in photo library expands incrementally toward 200 items.
* **3-Object Mashups + Pin-to-Lock**: Roll 3 contrasting silhouettes (e.g., *Brass Compass* + *Clay Amphora* + *Origami Crane*), pin the 1 or 2 objects you love, and reroll only the remaining slot.
* **24 Art Style & Material Modifiers**: Optional randomized media and rendering constraints (charcoal contour, cross-hatched ink, gouache still life, isometric technical line, dramatic chiaroscuro, watercolor wash, etc.).
* **5 / 10 / 15-Minute Sketch Timer**: Built-in countdown timer tailored to gesture warmups, value studies, and timed illustration drills.

---

## Current 52 Objects With Built-In 4:3 Reference Pictures

All 52 photographs below are live in the **[Random Objects to Draw](https://randomobjectgeneratoronline.com/random-objects-to-draw)** workbench via `/_d/objects/ref-photos` (uniformly framed at `640×480` 4:3 for clean silhouette and value study):

| Material / Form Study Group | Objects With Built-In Reference Photos |
| :--- | :--- |
| **Metal, Brass & Mechanical** | `Antique Lantern`, `Brass Compass`, `Brass Telescope`, `Caged Candleholder`, `Cast Iron Candlestick`, `Copper Kettle`, `Enamel Camp Mug`, `Gramophone`, `Hanging Birdcage`, `Iron Skeleton Key`, `Pocket Watch`, `Rotary Telephone`, `Tin Wind-Up Robot`, `Vintage Camera Lens`, `Vintage Typewriter`, `Wind Chime` |
| **Glass, Crystal & Translucent** | `Crystal Prism`, `Flower Vase`, `Glass Hourglass`, `Glass Perfume Bottle`, `Glass Terrarium`, `Hand-Blown Goblet`, `Ship in a Bottle`, `Stained Glass Panel` |
| **Ceramic, Clay & Stone** | `Ceramic Mask`, `Ceramic Mushroom`, `Ceramic Owl Figurine`, `Ceramic Teapot`, `Clay Amphora`, `Porcelain Teacup`, `Sculpted Bust`, `Stacked Stones`, `Stone Gargoyle`, `Succulent Planter` |
| **Wood, Paper & Woven Fiber** | `Acoustic Guitar`, `Folding Hand Fan`, `Knotted Rope Coil`, `Nested Matryoshka`, `Origami Crane`, `Paper Airplane`, `Paper Boat`, `Paper Lantern`, `Wax Seal Stamp`, `Wicker Picnic Basket`, `Wooden Chess Knight`, `Wooden Mannequin`, `Wooden Spinning Top` |
| **Organic & Mixed Curiosities** | `Bonsai Tree`, `Feather Quill`, `Hot Air Balloon Model`, `Pinecone`, `Spiral Seashell` |

---

## Four High-Yield Timed Sketch Drills

### 1. The 5-Minute Silhouette & Shape-Language Warmup
* **Setup**: Open **[Random Objects to Draw](https://randomobjectgeneratoronline.com/random-objects-to-draw)**, toggle **With Ref Photos (52)**, set Count = `3`, and start the **5-minute timer**.
* **Goal**: Block in all three objects using pure 2-value silhouettes (light vs. shadow) without lifting into fine detail. Focus on recognizable outer contours (*Stone Gargoyle*, *Brass Telescope*, *Paper Lantern*).

### 2. The 10-Minute Material Contrast Study
* **Setup**: Roll `3` objects and use **Pin-to-Lock** until you have three distinct surface materials—for example:
  * **Specular glass**: `Hand-Blown Goblet` or `Glass Perfume Bottle`
  * **Matte stone/clay**: `Clay Amphora` or `Sculpted Bust`
  * **Brushed/aged metal**: `Copper Kettle` or `Vintage Camera Lens`
* **Goal**: Spend 10 minutes contrasting sharp specular highlights against soft diffused core shadows.

### 3. The 15-Minute Surreal Still-Life Mashup
* **Setup**: Keep 2 classic drawing objects pinned, then switch category to **Weird & Quirky** (or jump to the **[Obscure Object Generator](https://randomobjectgeneratoronline.com/obscure-object-generator)**) for your 3rd object.
* **Goal**: Compose all three items into one cohesive perspective scene on a single tabletop, then click **Download PNG Challenge Card** (watermark-free 1200×675) to share the prompt alongside your finished artwork on social media or art Discord servers.

### 4. Local CLI Drill for Sketchbook Automation
Generate a reproducible weekly drawing challenge list from this repository:

```bash
python3 scripts/pick_objects.py --category drawing --count 7 --seed 20261208
```
