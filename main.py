import os

# One-line grandma text entry.
ENTRY = "I don't need Life Alert, dear — I have a neighbor with binoculars and absolutely no hobbies."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
