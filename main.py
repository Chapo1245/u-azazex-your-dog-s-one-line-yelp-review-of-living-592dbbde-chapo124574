import os

REVIEW = (
    "★★★★☆ He logs my poops in a spreadsheet and phones the vet "
    "about Tuesday's 'texture' — then naps with one hand on my ribs, "
    "checking I'm still breathing. Guarding him anyway."
)


def main():
    assert 1 <= len(REVIEW) <= 199
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
