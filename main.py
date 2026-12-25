"""The Funniest One-Line Excuse for Being Late to Work.

Gate: /output/entry.txt, UTF-8, 1-140 characters.
"""

import os

ENTRY = "Sorry I'm late — my alarm and I are in couples therapy, and today it chose to work on itself instead of waking me."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    assert "\n" not in ENTRY
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Creative note: Alarm in couples therapy choosing self-work over its one job; speakable in one breath.
