# PadPulse Lesson Examples & Schema

Official example lessons, custom lesson pack, JSON schema reference, and validator for **[PadPulse](https://padpulsestudio.com/)** — a native macOS finger-drumming & rhythm practice studio built for the Akai MPD218 and any 4×4 MIDI pad controller.

## Included Lessons (31 Total)

### Starter Example Grooves (5)

| File | Title | Difficulty | BPM | Focus |
| :--- | :--- | :--- | :---: | :--- |
| [`lessons/01_first_pulse.json`](lessons/01_first_pulse.json) | First Pulse | Beginner | 86 | Lock into the pocket with Kick and Snare |
| [`lessons/07_lo_fi_chillhop.json`](lessons/07_lo_fi_chillhop.json) | Lo-Fi Chillhop | Beginner | 78 | Laid-back dusty groove with warm shaker texture |
| [`lessons/03_classic_boom_bap.json`](lessons/03_classic_boom_bap.json) | Classic Boom Bap | Intermediate | 92 | 90s hip-hop groove with open/closed hat choke |
| [`lessons/04_syncopated_funk.json`](lessons/04_syncopated_funk.json) | Syncopated Funk | Intermediate | 100 | Crisp rimshot accents and 16th-note kick bounce |
| [`lessons/06_trap_hihat_rolls.json`](lessons/06_trap_hihat_rolls.json) | Trap Hi-Hat Rolls | Challenge | 128 | Fast 16th hat flurries over heavy 808 drops & claps |

### Custom Song & Groove Pack (26)

| File | Title | Difficulty | BPM | Focus |
| :--- | :--- | :--- | :---: | :--- |
| [`lessons/41_final_countdown.json`](lessons/41_final_countdown.json) | The Final Countdown | Challenge | 118 | 80s arena rock anthem: intro tom fill, main riff & chorus |
| [`lessons/42_smells_like_teen_spirit.json`](lessons/42_smells_like_teen_spirit.json) | Smells Like Teen Spirit | Intermediate | 116 | Iconic grunge intro fill, quiet verse & explosive chorus |
| [`lessons/43_smooth_criminal.json`](lessons/43_smooth_criminal.json) | Smooth Criminal | Challenge | 116 | Iconic 80s pop-funk bassline, crisp hats & Chorus 1 |
| [`lessons/44_in_the_air_tonight.json`](lessons/44_in_the_air_tonight.json) | In the Air Tonight | Intermediate | 96 | Iconic Phil Collins tom fill & climax rock groove |
| [`lessons/45_back_in_black.json`](lessons/45_back_in_black.json) | Back In Black | Intermediate | 95 | Tight AC/DC rock pocket, backbeat & Beat-1 crashes |
| [`lessons/46_livin_on_a_prayer.json`](lessons/46_livin_on_a_prayer.json) | Livin' on a Prayer | Intermediate | 123 | Arena rock groove with driving chorus tom fills |
| [`lessons/47_californication.json`](lessons/47_californication.json) | Californication | Intermediate | 96 | RHCP syncopated snare-kick pocket & ride chorus |
| [`lessons/48_basket_case.json`](lessons/48_basket_case.json) | Basket Case | Challenge | 168 | Fast 168 BPM punk beat with explosive tom bursts |
| [`lessons/49_everlong.json`](lessons/49_everlong.json) | Everlong | Challenge | 150 | Driving 150 BPM alt-rock snare & crash endurance |
| [`lessons/50_enter_sandman.json`](lessons/50_enter_sandman.json) | Enter Sandman | Intermediate | 123 | Heavy Metallica intro tom build-up & main riff |
| [`lessons/51_good_times_bad_times.json`](lessons/51_good_times_bad_times.json) | Good Times Bad Times | Challenge | 91 | Bonham kick triplets, cowbell & classic tom fills |
| [`lessons/52_rock_and_roll.json`](lessons/52_rock_and_roll.json) | Rock and Roll | Challenge | 160 | Classic 160 BPM Led Zeppelin intro & rock drive |
| [`lessons/53_sweet_child_o_mine.json`](lessons/53_sweet_child_o_mine.json) | Sweet Child O' Mine | Intermediate | 128 | Classic 80s rock groove, pickups & crash accents |
| [`lessons/54_tom_sawyer.json`](lessons/54_tom_sawyer.json) | Tom Sawyer | Challenge | 88 | Rush prog-rock groove & Neil Peart 55-tom break |
| [`lessons/55_highway_star.json`](lessons/55_highway_star.json) | Highway Star | Challenge | 174 | 174 BPM Deep Purple speed run & rapid tom fills |
| [`lessons/56_smoke_on_the_water.json`](lessons/56_smoke_on_the_water.json) | Smoke On The Water | Intermediate | 120 | Iconic riff entrance & classic rock tom fills |
| [`lessons/57_billie_jean.json`](lessons/57_billie_jean.json) | Billie Jean | Intermediate | 117 | Iconic MJ 80s drum pocket, crisp hats & chorus fill |
| [`lessons/58_beat_it.json`](lessons/58_beat_it.json) | Beat It | Intermediate | 139 | Driving 139 BPM pop-rock groove & signature guitar riff |
| [`lessons/59_thriller.json`](lessons/59_thriller.json) | Thriller | Intermediate | 120 | Funky synth-bass groove with cowbell, hats & claps |
| [`lessons/60_bad.json`](lessons/60_bad.json) | Bad | Intermediate | 114 | Punchy 114 BPM synth-funk beat with rimshot & shaker |
| [`lessons/62_rock_with_you.json`](lessons/62_rock_with_you.json) | Rock with You | Beginner | 114 | Silky disco-pop pocket with classic fill transitions |
| [`lessons/63_dont_stop_til_you_get_enough.json`](lessons/63_dont_stop_til_you_get_enough.json) | Don't Stop 'Til Enough | Challenge | 120 | High-energy disco-funk groove with 16th shaker & hats |
| [`lessons/64_guns_n_roses_welcome_to_the_jungle.json`](lessons/64_guns_n_roses_welcome_to_the_jungle.json) | Guns N Roses Welcome To The Jungle | Challenge | 105 | Imported MIDI groove (105 BPM, 96 bars) |
| [`lessons/65_finally_free_outro.json`](lessons/65_finally_free_outro.json) | Finally Free (Outro) | Challenge | 80 | Dream Theater Mike Portnoy outro groove & 43-tom solo |
| [`lessons/65_nights_like_these.json`](lessons/65_nights_like_these.json) | Nights Like These | Challenge | 110 | Imported MIDI groove (110 BPM, 46 bars) |
| [`lessons/66_michael_jackson_black_or_white.json`](lessons/66_michael_jackson_black_or_white.json) | Michael Jackson Black Or White | Challenge | 120 | Imported MIDI groove (120 BPM, 48 bars) |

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
