"""Write one sticky-note line for the bathroom mirror."""
import os
from pathlib import Path

GREETING_BITS = ["Morning", ", ", "sleepy", "head"]
MIRROR_DETAIL = ["tooth", "paste on your ", "chin"]
SHOE_DETAIL = ["other shoe ", "under the ", "couch"]
KITCHEN_DETAIL = ["coffee's ", "wait", "ing"]
CLOSING_BITS = ["I'm proud of you ", "already", " \u2014 go ", "get 'em."]

def join_bits(bits):
    """Glue small fragments back into a readable phrase."""
    return "".join(bits).strip()

def list_details(details):
    """Join three morning details the way a person would scribble them."""
    first, second, third = details
    return f"{first}, {second}, {third}"

def build_note():
    greeting = join_bits(GREETING_BITS)
    details = [join_bits(MIRROR_DETAIL), join_bits(SHOE_DETAIL),
               join_bits(KITCHEN_DETAIL)]
    closing = join_bits(CLOSING_BITS)
    return f"{greeting} \u2014 {list_details(details)}. {closing}"

def check_note(note):
    assert 1 <= len(note) <= 140, "note must fit the 140-character gate"
    assert "\n" not in note and "\r" not in note, "note must be one line"
    assert note.strip() == note, "no stray padding on a sticky note"
    return note

def main():
    note = check_note(build_note())
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(note + "\n", encoding="utf-8")
    print(note)

if __name__ == "__main__":
    main()
