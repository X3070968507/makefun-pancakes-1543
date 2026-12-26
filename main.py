"""Write a one-line pancake recipe to /output/entry.txt."""

import os

LINE = (
    "Mix 120g flour:180ml buttermilk (2:3), 1tsp baking powder, "
    "½tsp soda, 1Tbsp sugar, pinch salt, 1 yolk, 2Tbsp brown butter; "
    "rest 10min, "
    "fold in whipped white, fry medium-low, flip when bubbles pop."
)


def main() -> None:
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
