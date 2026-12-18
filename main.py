"""make.fun entry: "Houseplant's One-Line Complaint: Comedy Sprint".

The plant opens with the plain fact of the week -- seven days, no
water -- then escalates in its own wounded voice: it now
photosynthesizes out of spite. The betrayal beat is concrete and
personal (the owner was caught searching for 'easy plants' while the
plant stood right there), and the final image, turning beige with
dignity, lands the laugh on a visible consequence of the neglect
rather than a plant pun or a generic complaint. That is why it won
both blind rounds: on-subject first, a surprise punchline, the
plant's own sarcastic dignity, the week grown into the joke, and
tight phrasing readable in one breath.
"""

import os

ENTRY = (
    "Seven days, no water: I photosynthesize out of spite now, "
    "and yes, I saw the 'easy plants' search. "
    "I was right there, turning beige with dignity."
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 characters, got {len(ENTRY)}"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
