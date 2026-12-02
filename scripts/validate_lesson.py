#!/usr/bin/env python3
"""Validate PadPulse lesson JSON files for schema, playability, and musical bounds."""

import json
import sys
from pathlib import Path

VALID_DIFFICULTIES = {"Beginner": 1, "Intermediate": 2, "Challenge": 3}
VALID_INSTRUMENTS = {"bass", "epiano", "pad", "pluck", "rock_guitar"}


def is_printable_ascii(text: str) -> bool:
    return all(32 <= ord(ch) <= 126 for ch in text)


def validate_file(path: Path, seen_ids: set) -> list[str]:
    errors = []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        return [f"{path.name}: invalid JSON ({exc})"]

    for field in ("id", "title", "subtitle", "difficulty", "difficultyRank", "bpm", "beatsPerBar", "totalBars", "lanes"):
        if field not in data:
            errors.append(f"{path.name}: missing required field '{field}'")
    if errors:
        return errors

    lid = data["id"]
    if lid != path.stem:
        errors.append(f"{path.name}: id '{lid}' does not match filename stem '{path.stem}'")
    if lid in seen_ids:
        errors.append(f"{path.name}: duplicate lesson id '{lid}'")
    seen_ids.add(lid)

    if not is_printable_ascii(data["title"]):
        errors.append(f"{path.name}: title contains non-ASCII characters (FontRenderer supports ASCII 32..126)")
    if not is_printable_ascii(data["subtitle"]):
        errors.append(f"{path.name}: subtitle contains non-ASCII characters (FontRenderer supports ASCII 32..126)")

    diff = data["difficulty"]
    rank = data["difficultyRank"]
    if diff not in VALID_DIFFICULTIES or VALID_DIFFICULTIES[diff] != rank:
        errors.append(f"{path.name}: difficulty '{diff}' does not match difficultyRank {rank}")

    bpm = data["bpm"]
    bpb = data["beatsPerBar"]
    total_bars = data["totalBars"]
    total_beats = bpb * total_bars
    if not (50 <= bpm <= 220):
        errors.append(f"{path.name}: bpm {bpm} out of range [50, 220]")
    if bpb <= 0 or total_bars <= 0:
        errors.append(f"{path.name}: beatsPerBar and totalBars must be positive")

    lanes = data["lanes"]
    if not isinstance(lanes, list) or not lanes:
        errors.append(f"{path.name}: lanes must be a non-empty list")
    elif len(set(lanes)) != len(lanes):
        errors.append(f"{path.name}: duplicate pad ids in lanes")
    for p in lanes:
        if not isinstance(p, int) or not (0 <= p <= 15):
            errors.append(f"{path.name}: invalid lane pad id {p}")
    lane_set = set(lanes)

    # Expand and validate drum notes
    drum_notes = []
    for n in data.get("notes", []):
        drum_notes.append(n)
    for pat in data.get("patterns", []):
        start_bar = pat.get("startBar", 0)
        pat_bars = pat.get("patternBars", 1)
        rep = pat.get("repeatBars", 1)
        for r in range(rep):
            off = (start_bar + r * pat_bars) * bpb
            for n in pat.get("notes", []):
                c = dict(n)
                c["beat"] = off + n["beat"]
                drum_notes.append(c)

    if not drum_notes:
        errors.append(f"{path.name}: lesson contains no drum notes")

    used_pads = set()
    for idx, n in enumerate(drum_notes):
        pad = n.get("pad")
        beat = n.get("beat")
        vel = n.get("velocity", 0.85)
        if not isinstance(pad, int) or not (0 <= pad <= 15):
            errors.append(f"{path.name}: drum note #{idx} has invalid pad {pad}")
            continue
        used_pads.add(pad)
        if pad not in lane_set:
            errors.append(f"{path.name}: drum note #{idx} uses pad {pad} which is missing from lanes {lanes}")
        if beat is None or beat < 0.0 or beat >= total_beats:
            errors.append(f"{path.name}: drum note #{idx} beat {beat} outside [0, {total_beats})")
        if not (0.05 <= vel <= 1.0):
            errors.append(f"{path.name}: drum note #{idx} velocity {vel} outside [0.05, 1.0]")

    unused_lanes = lane_set - used_pads
    if unused_lanes:
        errors.append(f"{path.name}: lanes {sorted(unused_lanes)} have no drum notes")

    # Expand and validate backing events
    backing_events = []
    for ev in data.get("backing", []):
        backing_events.append(ev)
    for pat in data.get("backingPatterns", []):
        start_bar = pat.get("startBar", 0)
        pat_bars = pat.get("patternBars", 1)
        rep = pat.get("repeatBars", 1)
        for r in range(rep):
            off = (start_bar + r * pat_bars) * bpb
            for ev in pat.get("events", []):
                c = dict(ev)
                c["beat"] = off + ev["beat"]
                backing_events.append(c)

    if not backing_events:
        errors.append(f"{path.name}: lesson has no musical backing track events")

    for idx, ev in enumerate(backing_events):
        beat = ev.get("beat")
        dur = ev.get("duration", 1.0)
        inst = ev.get("instrument", "epiano")
        if inst not in VALID_INSTRUMENTS:
            errors.append(f"{path.name}: backing event #{idx} has unknown instrument '{inst}'")
        if beat is None or beat < 0.0 or beat >= total_beats:
            errors.append(f"{path.name}: backing event #{idx} beat {beat} outside [0, {total_beats})")
        if dur <= 0.0:
            errors.append(f"{path.name}: backing event #{idx} duration must be positive")
        if "notes" in ev:
            for m in ev["notes"]:
                if not isinstance(m, int) or not (21 <= m <= 108):
                    errors.append(f"{path.name}: backing event #{idx} midi note {m} outside [21, 108]")
        elif "midiNote" in ev:
            m = ev["midiNote"]
            if not isinstance(m, int) or not (21 <= m <= 108):
                errors.append(f"{path.name}: backing event #{idx} midiNote {m} outside [21, 108]")
        else:
            errors.append(f"{path.name}: backing event #{idx} missing 'midiNote' or 'notes'")

    return errors


def main() -> int:
    targets = [Path(arg) for arg in sys.argv[1:]] or [Path("assets/lessons")]
    files: list[Path] = []
    for t in targets:
        if t.is_dir():
            files.extend(sorted(t.glob("*.json")))
        elif t.is_file():
            files.append(t)
        else:
            print(f"Path not found: {t}", file=sys.stderr)
            return 1

    if not files:
        print("No lesson JSON files found.", file=sys.stderr)
        return 1

    seen_ids: set[str] = set()
    all_errors: list[str] = []
    for f in files:
        all_errors.extend(validate_file(f, seen_ids))

    if all_errors:
        for err in all_errors:
            print(f"ERROR: {err}", file=sys.stderr)
        print(f"\nValidation failed with {len(all_errors)} error(s) across {len(files)} file(s).", file=sys.stderr)
        return 1

    print(f"OK: Validated {len(files)} lesson file(s) with 0 errors.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
