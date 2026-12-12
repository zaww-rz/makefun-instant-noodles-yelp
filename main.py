"""A pack of instant noodles reviews its human, Yelp-style, in one line.

Bounty limit: 199 characters. The pack is happy to be the reliable
2 a.m. emergency food — it only docks one star because the emergency
keeps turning out to be an ordinary Tuesday.
"""

from pathlib import Path

# The joke is a redefinition: "emergency" sounds dramatic until the
# final word reveals it is just a normal weeknight, again — the pack
# is not emergency food, it is the dinner plan. Keeping "Tuesday"
# last lets the punch land with nothing after it, and the specific
# "straight from the pot" detail keeps the scene instantly visual.
REVIEW = (
    "4 stars: excellent emergency food at 2 a.m., eaten straight "
    "from the pot — deducted one because every emergency is just Tuesday."
)

OUT = Path("/output/entry.txt")


def main() -> None:
    """Print the review and save it as the single entry line."""
    print(REVIEW)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
