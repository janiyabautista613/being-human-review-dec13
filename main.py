#!/usr/bin/env python3
"""Write a one-line product review of being human.

Drafting notes (candidates considered, then trimmed for economy):
- Warranty expiring at thirty / sleeping wrong as an injury: instant,
  but a familiar meme with only one beat.
- Body notifications (hunger, bladder, anxiety) with no mute button:
  fresh product framing, but the list padded the punchline.
- A brain replaying embarrassing moments at 3am: specific, but narrower.
- Winning choice: star-rating arithmetic as the joke itself, a rule-of-
  three deduction list (taxes, back pain, shower arguments), and a
  concrete, everyday final image instead of a generic complaint.
"""

import os

REVIEW = (
    "Five stars for thumbs and snacks, minus three for taxes, back pain, "
    "and winning shower arguments three days too late: ★★☆☆☆"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
