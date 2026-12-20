import os

ENTRY = "I practiced my sick voice so convincingly my wife called an ambulance; the paramedic called in sick too, and now we're both recovering on the couch."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
