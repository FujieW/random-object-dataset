# Pictionary Word Lists & Party Game Guide

Running Pictionary, charades, or classroom guessing games off generic word generators usually breaks down in two ways: un-drawable abstract words (*"nostalgia"*, *"bureaucracy"*) stall the round, and passing one phone around lets the next player accidentally glimpse the secret word.

The **[Pictionary Word Generator](https://randomobjectgeneratoronline.com/pictionary-word-generator)** solves both issues with 1,240 strictly physical, brand-free objects, visual complexity filtering, and a one-tap **Hide Words** blur shield.

---

## Difficulty Calibration Across All 1,240 Objects

Every item in `data/objects.json` carries a `difficulty` tier calibrated for fast sketching and visual recognition under a 60-second clock:

| Tier | Drawing Complexity | Best Audience | Representative Examples |
| :---: | :--- | :--- | :--- |
| **Easy** | Iconic outer silhouette, 3–6 basic strokes, zero ambiguity | Kids (ages 6+), mixed-age family parties, beginner ESL classes | `Table Lamp`, `Ceramic Mug`, `Soccer Ball`, `Umbrella`, `Paper Airplane`, `Baseball Cap` |
| **Medium** | Multi-part geometry or distinct context cues needed | Teens, adult game nights, team-building icebreakers | `Brass Compass`, `Glass Hourglass`, `Wicker Picnic Basket`, `Feather Quill`, `Pocket Watch`, `Cast Iron Skillet` |
| **Hard** | Intricate detail, niche silhouette, or obscure antique/sci-fi form | Art students, experienced Pictionary groups, hard-mode tournaments | `Vintage Typewriter`, `Ship in a Bottle`, `Plasma Globe`, `Cipher Wheel`, `Stone Gargoyle`, `Curling Stone` |

---

## Pass-the-Phone Host Workflow (Zero Peeking)

1. Open **[Pictionary Word Generator](https://randomobjectgeneratoronline.com/pictionary-word-generator)** on a phone, iPad, or laptop.
2. Choose **Easy**, **Medium**, or **Hard** (or keep **All** for mixed difficulty) and confirm **No Repeats** is enabled so previously played words stay excluded even if you refresh the browser.
3. Tap **Hide Words** to blur the card before handing the device to the next artist.
4. The active drawer taps to reveal the object, taps **Hide Words** again (or places the device face down), and hits the built-in **60-second timer**.
5. Score the round directly in the built-in **Team A vs. Team B** scoreboard, then click **Generate** for the next turn.

---

## Seasonal & Group Game Variations

* **Holiday & Family Gatherings**: Set difficulty to **Easy + Medium** and filter to **Kitchen & Food** (`124` items), **Everyday & Household** (`107` items), and **Classroom Safe (Kids)** (`225` items) so grandparents and kids can play on equal footing.
* **Hard-Mode Artist Showdown**: Combine **Hard** difficulty with the **[Obscure Object Generator](https://randomobjectgeneratoronline.com/obscure-object-generator)** (`103` Weird & Quirky curiosities) and cut the round timer to 45 seconds.
* **Printable Offline Round Sheets**: Click **Export CSV** or **Export TXT** inside the web app—or run the local CLI in this repo to print a 30-word deck for cabin trips or classrooms without Wi-Fi:

```bash
# Export 30 easy classroom-safe Pictionary cards as CSV
python3 scripts/pick_objects.py --category classroom-kids --difficulty easy --count 30 --format csv > pictionary_easy_30.csv

# Export 20 hard-mode adult party cards with a reproducible seed
python3 scripts/pick_objects.py --category all --difficulty hard --count 20 --seed 99
```
