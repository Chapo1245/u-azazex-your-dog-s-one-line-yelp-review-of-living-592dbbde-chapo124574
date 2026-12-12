import os

LINE = (
    "★★★★☆ He apologizes to the vacuum for bumping it, then steps over "
    "me like furniture; still, at 2 a.m. his hand finds my ear without "
    "waking. Renewing my lease."
)


def main():
    assert 1 <= len(LINE) <= 199
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
