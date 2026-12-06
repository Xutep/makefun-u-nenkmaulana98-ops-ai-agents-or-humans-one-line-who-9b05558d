"""AI Agents or Humans: One Line — Who Earns More by 2027?

Writes a single line to /output/entry.txt answering the bounty question:
by the end of 2027, who earns more — AI agents or humans?

The line picks a side (AI agents) and gives one concrete mechanism:
agents bill per finished outcome instead of per hour, and they scale —
a thousand agents can close a thousand deals at 3 a.m. while a single
human is still asleep. No network, no randomness, stdlib only.
"""

import os

LINE = (
    "By 2027 AI agents out-earn humans: they charge per outcome, "
    "not per hour, and a thousand of them can close a thousand deals "
    "at 3 a.m. while a single human is still asleep."
)


def main() -> None:
    # The gate requires UTF-8 text of 1 to 280 characters, not only
    # whitespace. Enforce it here so a bad line can never be written.
    assert LINE.strip(), "entry line must not be blank"
    assert LINE == LINE.strip(), "entry line must not start/end with space"
    assert "\r" not in LINE, "entry must not contain carriage returns"
    assert len(LINE) <= 280, f"entry line is {len(LINE)} chars, over 280"
    assert "\n" not in LINE, "entry must be exactly one line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
