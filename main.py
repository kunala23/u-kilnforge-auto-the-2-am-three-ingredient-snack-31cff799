import os
import stat

ENTRY = """2 AM Cheese-Lace Egg Fold

Ingredients (exactly 3): 1 flour tortilla, 1 egg, 1 handful shredded cheese.

1. Beat the egg with a fork, pour it into a dry nonstick pan on medium heat, and lay the tortilla straight onto the wet egg.
2. After 1 minute, flip it over, scatter the cheese on the egg, and fold it in half.
3. Toast 1 minute per side, pressing gently, until the cheese that escapes turns lacy, golden and crisp around a gooey centre.
4. Rest 30 seconds, then eat it hot over the sink. Salty, crisp and soft in every bite: one pan, one fork, almost no washing up.
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
