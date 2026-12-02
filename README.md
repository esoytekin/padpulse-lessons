# PadPulse Lesson Examples & Schema

Official example lessons, JSON schema reference, and validator for **[PadPulse](https://padpulse.emrah-solenoid.workers.dev/)** — a native macOS finger-drumming & rhythm practice studio built for the Akai MPD218 and any 4×4 MIDI pad controller.

## Included Example Lessons

These 5 original, royalty-free grooves cover all three difficulty tiers and demonstrate repeating patterns, fills, hat chokes, and multi-instrument backing tracks:

| File | Title | Difficulty | BPM | Focus |
| :--- | :--- | :--- | :---: | :--- |
| [`lessons/01_first_pulse.json`](lessons/01_first_pulse.json) | First Pulse | Beginner | 86 | Kick & Snare pocket fundamentals |
| [`lessons/07_lo_fi_chillhop.json`](lessons/07_lo_fi_chillhop.json) | Lo-Fi Chillhop | Beginner | 82 | Laid-back beat with warm Rhodes chords |
| [`lessons/03_classic_boom_bap.json`](lessons/03_classic_boom_bap.json) | Classic Boom Bap | Intermediate | 92 | Syncopated 90s hip-hop groove |
| [`lessons/04_syncopated_funk.json`](lessons/04_syncopated_funk.json) | Syncopated Funk | Intermediate | 104 | Ghost notes, open/closed hat chokes, clavinet |
| [`lessons/06_trap_hihat_rolls.json`](lessons/06_trap_hihat_rolls.json) | Trap Hi-Hat Rolls | Challenge | 138 | Fast 16th/32nd hat rolls & 808 sub drops |

---

## How to Use Custom Lessons in PadPulse

Drop any `.json` lesson file into:

```bash
~/.padpulse/lessons/
```

PadPulse watches `~/.padpulse/lessons/` and **live-reloads new or edited lessons automatically within ~1.5 seconds** — no restart required.

> **Tip:** If a file in `~/.padpulse/lessons/` uses the same `"id"` as a built-in lesson, your local file cleanly overrides it without creating duplicates. You can also import any `.mid` file directly inside PadPulse.

---

## Lesson JSON Schema

### Top-Level Fields

| Field | Type | Description |
| :--- | :--- | :--- |
| `id` | `string` | Unique lowercase `snake_case` identifier matching the filename stem (e.g. `"80_funky_drummer_drill"`) |
| `title` | `string` | Concise display title (2–4 words, printable ASCII `32..126`) |
| `subtitle` | `string` | Short description under ~55 characters (printable ASCII `32..126`) |
| `difficulty` | `string` | `"Beginner"`, `"Intermediate"`, or `"Challenge"` |
| `difficultyRank` | `integer` | `1` (Beginner), `2` (Intermediate), or `3` (Challenge) |
| `bpm` | `number` | Tempo in BPM (`60`–`180`) |
| `beatsPerBar` | `integer` | Usually `4` |
| `totalBars` | `integer` | Usually `8` (or `4`, `12`, `16`) |
| `lanes` | `integer[]` | Top-to-bottom highway lane order; every pad triggered in the lesson **must** be listed here |
| `patterns` | `object[]` | Optional repeating drum pattern blocks (`startBar`, `patternBars`, `repeatBars`, `notes`) |
| `notes` | `object[]` | Optional explicit drum note list (`beat`, `pad`, `velocity`, optional `accent`) |
| `backing` | `object[]` | Optional tempo-synced backing synth events (`beat`, `duration`, `instrument`, `midiNote` or `notes`, `velocity`) |
| `backingPatterns` | `object[]` | Optional repeating backing blocks (`startBar`, `patternBars`, `repeatBars`, `events`) |

### Minimal Example

```json
{
  "id": "80_starter_groove",
  "title": "Starter Groove",
  "subtitle": "Simple 4-bar kick, snare, and closed hat pocket",
  "difficulty": "Beginner",
  "difficultyRank": 1,
  "bpm": 96,
  "beatsPerBar": 4,
  "totalBars": 4,
  "lanes": [2, 1, 0],
  "patterns": [
    {
      "startBar": 0,
      "patternBars": 1,
      "repeatBars": 4,
      "notes": [
        { "beat": 0.0, "pad": 0, "velocity": 0.95, "accent": true },
        { "beat": 0.0, "pad": 2, "velocity": 0.72 },
        { "beat": 0.5, "pad": 2, "velocity": 0.58 },
        { "beat": 1.0, "pad": 1, "velocity": 0.92 },
        { "beat": 1.0, "pad": 2, "velocity": 0.72 },
        { "beat": 1.5, "pad": 2, "velocity": 0.58 },
        { "beat": 2.0, "pad": 0, "velocity": 0.90 },
        { "beat": 2.0, "pad": 2, "velocity": 0.72 },
        { "beat": 2.5, "pad": 2, "velocity": 0.58 },
        { "beat": 3.0, "pad": 1, "velocity": 0.92 },
        { "beat": 3.0, "pad": 2, "velocity": 0.72 },
        { "beat": 3.5, "pad": 2, "velocity": 0.58 }
      ]
    }
  ],
  "backing": [
    { "beat": 0.0, "duration": 3.8, "instrument": "epiano", "notes": [57, 60, 64, 67], "velocity": 0.65 },
    { "beat": 0.0, "duration": 1.8, "instrument": "bass", "midiNote": 33, "velocity": 0.78 }
  ]
}
```

---

## 16-Pad Akai MPD218 Drum Map

| Pad ID | Physical Pad | Instrument | Keyboard Key | Notes |
| :---: | :---: | :--- | :---: | :--- |
| `0` | Pad 1 | Kick | `Z` | Center punchy kick |
| `1` | Pad 2 | Snare | `X` | Crisp snare body + wires |
| `2` | Pad 3 | Closed Hat | `C` | Chokes Pad 3 (Open Hat) |
| `3` | Pad 4 | Open Hat | `V` | Sustaining hat, choked by Pad 2 |
| `4` | Pad 5 | Clap | `A` | Studio/808 clap |
| `5` | Pad 6 | Rimshot | `S` | Woody rimshot / cross-stick |
| `6` | Pad 7 | Low Tom | `D` | Resonant floor tom |
| `7` | Pad 8 | Mid Tom | `F` | Mid rack tom |
| `8` | Pad 9 | High Tom | `Q` | High rack tom |
| `9` | Pad 10 | Crash | `W` | Shimmering crash cymbal |
| `10` | Pad 11 | Ride | `E` | Bell ping + wash |
| `11` | Pad 12 | Cowbell | `R` | 808 dual-square cowbell |
| `12` | Pad 13 | 808 Sub | `1` | Monophonic deep 808 bass drop |
| `13` | Pad 14 | Woodblock | `2` | Resonant wood knock |
| `14` | Pad 15 | Shaker | `3` | Soft rhythmic shaker |
| `15` | Pad 16 | Tambourine | `4` | Bright metallic jingle |

### Backing Synth Instruments

- `"bass"` — Monophonic warm sub + filtered sawtooth (MIDI `28`–`52`)
- `"epiano"` — Warm Rhodes electric piano chords (MIDI `48`–`74`)
- `"pad"` — Lush detuned analog synth pad (long durations `3.6`–`7.8` beats)
- `"pluck"` — Snappy clavinet / house synth stab (short durations `0.25`–`0.6` beats)
- `"rock_guitar"` — Overdriven power-chord guitar (MIDI `40`–`62`)

---

## Validate Your Lessons

Run the included validator script before opening your lesson in PadPulse (or opening a pull request):

```bash
python3 scripts/validate_lesson.py lessons/
```

---

## Contributing Community Grooves

Pull requests with **original grooves, finger-drumming rudiments, and practice drills** are very welcome!

- Please submit **original, royalty-free patterns only** (no copyrighted commercial song transcriptions).
- Run `python3 scripts/validate_lesson.py lessons/` and make sure it passes with zero errors.
- License: MIT.
