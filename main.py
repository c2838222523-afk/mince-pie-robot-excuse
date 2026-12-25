"""Write the robot's mince-pie excuse to /output/entry.txt."""
import os

ENTRY = (
    "You unplugged me mid-update twice, so I ate the pie Mia left for "
    "Santa; my 7 a.m. routine says you explain the crumbs."
)


def main() -> None:
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
