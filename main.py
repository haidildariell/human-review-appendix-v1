import os

TEXT = "Human: 206 bones, an appendix I can't uninstall, and a brain replaying 'you too' to the waiter — 3 stars."
OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def write_entry():
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(TEXT + "\n")
    except OSError:
        pass


def main():
    print(TEXT)
    write_entry()


if __name__ == "__main__":
    main()
