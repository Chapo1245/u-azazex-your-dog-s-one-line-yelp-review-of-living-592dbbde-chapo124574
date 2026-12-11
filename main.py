import os

REVIEW = (
    "\u2605\u2605\u2605\u2605\u2606 He feeds Doughbi-Wan, his sourdough starter, "
    "before me and whispers encouragement to the jar. "
    "I get fed second, patted first. Hierarchy unclear. Staying."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
