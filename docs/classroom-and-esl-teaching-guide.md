# Classroom Safe, Household & ESL Teaching Guide

Projecting a random generator onto a classroom whiteboard or sharing a screen during a remote ESL session carries real risk if the pool contains inappropriate slang, abstract jargon, or invasive pop-up ads. Both **[Classroom Random Object Generator](https://randomobjectgeneratoronline.com/classroom-random-object-generator)** and **[Random Household Object Generator](https://randomobjectgeneratoronline.com/random-household-object-generator)** are built specifically for zero-login school Chromebooks, iPads, and live Zoom/Teams lessons.

---

## School & IT Privacy Guarantees

* **Zero Student Accounts or Logins**: No sign-up wall, no email collection, and no student PII stored anywhere.
* **Verifiable Zero-Upload Execution**: Runs 100% locally in the browser with vanilla JavaScript and `localStorage`. School IT staff can inspect the browser **DevTools Network tab** to confirm zero user data leaves the device.
* **Strictly SFW & Brand-Free**: All 225 items in the **Classroom Safe (Kids)** (`kd`) preset and 107 items in **Everyday & Household** (`ev`) are hand-vetted to exclude weapons, adult content, and trademarked franchises.

---

## Five Ready-to-Run Classroom & Remote Activities

### 1. A–Z Phonics & Starting-Letter Drills (K–3 & Beginner ESL)
* **Tool**: **[Classroom Random Object Generator](https://randomobjectgeneratoronline.com/classroom-random-object-generator)**
* **Setup**: Select a target starting letter in the **A–Z filter** (e.g., `B`, `C`, `S`, or `T`) and set Count = `4`.
* **Activity**: Project the 4 cards, have students pronounce each noun aloud, identify the initial consonant blend, and use one visual cue (`Wooden Building Blocks`, `Tin Lunchbox`, `Ceramic Mug`) in a spoken sentence.

### 2. Five-Minute Zoom / Teams Household Scavenger Hunt
* **Tool**: **[Random Household Object Generator](https://randomobjectgeneratoronline.com/random-household-object-generator)** (preloaded to 107 Everyday & Household items, default Count = `5`)
* **Activity**: Roll 5 everyday items (`Table Lamp`, `Wooden Spoon`, `Throw Pillow`, `Wall Clock`, `Ceramic Mug`), click **Copy List** to paste into chat, and give students or remote teammates 2 minutes to fetch or point to items on camera.

### 3. ESL Descriptive Adjectives & Prepositions Warmup
* **Tool**: **[Classroom Random Object Generator](https://randomobjectgeneratoronline.com/classroom-random-object-generator)**
* **Setup**: Roll `3` items and click **Copy + Category & Details** to paste clean structured prompts directly into **Google Docs**, **Google Slides**, or **Notion**.
* **Activity**: Students write a 3-sentence paragraph describing material, shape, and location without naming the object while classmates guess which card it is.

### 4. Story-Circle Speaking Prompt (Intermediate ESL / Drama)
* **Tool**: **[Random Object Generator](https://randomobjectgeneratoronline.com/)**
* **Setup**: Roll `5` objects across mixed categories (`Classroom Safe`, `Travel & Transport`, `Kitchen & Food`). Each student adds two sentences to a continuous class story and must incorporate the next object card.

### 5. Offline Worksheet Generation via CLI
Teachers and curriculum designers can export clean CSV/TXT handouts directly from this repository:

```bash
# Generate 12 easy objects starting with "B" for a phonics handout
python3 scripts/pick_objects.py --category classroom-kids --difficulty easy --letter b --count 12 --format csv

# Generate 15 everyday household objects for an ESL home vocabulary quiz
python3 scripts/pick_objects.py --category everyday --count 15 --seed 101
```
