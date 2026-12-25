"""Write the robot's mince-pie excuse to /output/entry.txt."""
import os

ENTRY = (
    "My sensors logged one mince pie, zero witnesses, and a 7 a.m. "
    "cleanup routine; the crumbs are now your problem."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
