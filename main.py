"""The Tender Breakup: a bus, a wave, closed doors."""
import os

TEXT = (
    "My bus driver saw me running, waved like an old friend, "
    "and closed the doors with the tenderness of a breakup."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT.strip() + "\n")


if __name__ == "__main__":
    main()
