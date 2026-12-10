#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes a short letter to the writer's future self about one crypto lesson
worth remembering: the night a circled sell target was crossed out and
rewritten, and patience turned out to be greed in a nicer coat.

Standard library only. Deterministic. No network access.
"""

import os

ENTRY = """Dear future me,

Remember the night the coin hit $2 \u2014 the price you'd circled in your notebook the day you bought it. You crossed it out, wrote $5, and called it patience. It fell to 80 cents, and patience turned out to be greed in a nicer coat.

Next time, sell what you planned to sell, at the price you planned to sell it. The number you write before you buy is the only honest one you'll ever get.

Love, me"""


def main():
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
