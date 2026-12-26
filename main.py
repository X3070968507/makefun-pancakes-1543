"""Write a one-line pancake recipe to /output/entry.txt."""

import os

LINE = (
    "Mix 120g flour:180ml buttermilk (2:3), 1tsp baking powder, "
    "½tsp soda, 1Tbsp sugar, pinch salt, 1 yolk, 2Tbsp brown butter; "
    "rest 10min, "
    "fold in whipped white, fry medium-low, flip when bubbles pop."
)


def validate(line: str) -> None:
    """Guard the bounty gate: one line, at most 200 characters, all cues."""
    if "\n" in line or not 1 <= len(line) <= 200:
        raise ValueError("entry must be a single line of 1-200 characters")
    for cue in ("2:3", "baking powder", "soda", "rest 10min",
                "medium-low", "bubbles pop"):
        if cue not in line:
            raise ValueError(f"recipe is missing cue: {cue}")


def main() -> None:
    validate(LINE)
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
