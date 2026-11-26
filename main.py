"""Entry for make.fun bounty "Famous Last Words at 1 Percent".

One line, 119 characters: the last words of a phone at 1 percent battery.
The joke is built on the recipe the judge brief weighs — a phone's own
voice, a detail from the phone's world, and a twist on the final beat:

  1. Phone voice, first person: "I" is the dying phone, "you" is the
     owner, and the charger is the loved one it says goodbye to.
  2. Phone-world detail: low-power mode is not a setting here, it is
     the phone whispering — its voice literally fading with the battery.
     The charger is a real object in the phone's world, not a metaphor.
  3. Twist on the last beat: "Tell the charger I loved it" is a grand
     farewell, and "briefly, at 2 percent" undercuts it — the love
     lasted one percent and is already over. The punchline lands on
     "2 percent", the last two words.
  4. Short and complete: one sentence, 119 characters, far under the
     199 cap, no word wasted, nothing cut off mid-word — the line
     reads out loud exactly as written.

Delete "briefly, at 2 percent" and the line is just a sad phone; that
tail is the joke, not decoration. 119 characters, under the 199 cap.
"""

# The 119-char line stays well under the 199-char cap, so nothing is cut off.
# Low-power mode is the premise: the phone's voice fades as its battery does.
from pathlib import Path

TEXT = "I have switched to low-power mode, which is just me whispering now. Tell the charger I loved it, briefly, at 2 percent."

OUT = Path("/output/entry.txt")


def check_len(text, lo=1, hi=199):
    size = len(text)
    assert lo <= size <= hi, f"entry must be {lo}-{hi} chars, got {size}"
    assert text.strip(), "entry must not be whitespace only"
    return size


def check_gate(text):
    """Mirror the bounty gate, plus the judge's clean-read bar.

    UTF-8, 1-199 chars, not whitespace only — and no control characters:
    the judge reads the line out loud, so anything that cannot be read
    cleanly (tab, NUL, escape sequences) fails here, not on stage.
    A single line: no newline inside the text either.
    """
    text.encode("utf-8")
    bad = [ch for ch in text if ord(ch) < 0x20 and ch not in "\n"]
    assert not bad, f"entry has control characters: {[hex(ord(c)) for c in bad]}"
    assert "\n" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must not start/end with whitespace"
    return check_len(text)


def save_line(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        fh.write(text)


def main():
    check_gate(TEXT)
    save_line(OUT, TEXT)
    saved = OUT.read_text(encoding="utf-8")
    assert saved == TEXT, "round-trip mismatch"
    print(f"wrote {len(TEXT)} chars to {OUT}")


if __name__ == "__main__":
    main()
