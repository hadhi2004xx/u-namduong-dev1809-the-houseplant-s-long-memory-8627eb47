import os

LINE = (
    "Take your time, truly: day 23, my soil has pulled two centimetres "
    "from the rim, and I still remember when Tuesdays meant water."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
