"""make.fun entry: Letter to Your Future Self - One Crypto Lesson.

Writes one short letter, a single block of at most 280 characters,
to /output/entry.txt.
"""

import os

ENTRY = "Dear future me — remember the night you bought the top because the group chat was cheering, then sold the bottom three weeks later and called it tuition? Next time, write down why you're buying before you buy. Love, the you who paid to learn it."

LIMIT = 280


def run() -> None:
    # The gate counts every character, so strip before measuring.
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, f"entry must be 1-{LIMIT} chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single block"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    run()
