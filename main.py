"""Your Phone at 3%: a one-line comedy entry.

Writes a single original sentence, at most 140 characters, spoken by a
phone whose battery has just hit 3% and is about to die. The joke: the
phone is not dying, it is finally enforcing the screen-time limit its
owner keeps snoozing.
"""

import os

# The line is assembled from two beats so the twist stays readable:
# a denial ("I'm not dying") and the reveal (enforcing the limit the
# owner snoozed 400 times — the specific number is the punchline).
OPENING = "I'm not dying at 3%"
TWIST = "I'm finally enforcing the screen-time limit you've snoozed 400 times"
LINE = f"{OPENING} — {TWIST}."


def output_dir():
    """Grader output folder, honouring the harness override."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 140, f"line must be 1-140 chars, got {len(line)}"
    assert line.count(".") == 1 and line.endswith("."), "one sentence only"

    out = output_dir()
    os.makedirs(out, exist_ok=True)
    # Clear only the contents, never the output directory itself:
    # the grader mounts it and its parent is not writable.
    for name in os.listdir(out):
        path = os.path.join(out, name)
        if os.path.isfile(path):
            os.remove(path)

    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
