import os

# One-line roast of a messy codebase, written to /output/entry.txt.
ROAST = "There's a 'temporary fix, remove later' comment from 2019 in my code, and that fix is now the only thing holding production together."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")


if __name__ == "__main__":
    main()
