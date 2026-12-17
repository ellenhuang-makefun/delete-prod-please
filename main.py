import os

PARTS = [
    "Please forgive me: ",
    "I deleted production, ",
    "then politely held the door ",
    "for four million rows ",
    "as they left. ",
    "Restore is running; ",
    "may I welcome each one ",
    "back by name?",

]

ENTRY = "".join(PARTS)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
