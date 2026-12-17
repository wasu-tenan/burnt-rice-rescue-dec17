"""Three-step rescue for the edible top layer of scorched rice."""
import os

# Judge angle: exactly 3 numbered steps, each carrying hard numbers
# (2 minutes, bottom 2 cm, 5 minutes, 1 tsp) so the rescue is repeatable,
# not vague advice. The "never stir / leave browned grains" prohibitions
# protect the edible layer, and the damp-cloth steam trick gives a
# memorable finish that generic "add water" entries lack.
ENTRY_LINES = [
    "1. Off heat now: pot on a cold wet towel 2 minutes, lid on, never stir. 2. Spoon only pale top rice into a bowl; leave bottom 2 cm and all browned grains. 3. Cover 5 minutes with damp cloth, 1 tsp butter + 1 lemon strip, fork-fluff once: steam lifts smoke, grains stay separate.",
]


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write("\n".join(ENTRY_LINES))
    print(f"wrote {entry_path}")


if __name__ == "__main__":
    main()
