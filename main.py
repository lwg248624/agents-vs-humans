import os

LINE = (
    "By the end of 2027, AI agents will ship better everyday apps than humans — "
    "not because they design better, but because they never get bored fixing the boring parts."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
