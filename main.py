import os

ENTRY = "Priya, thank you for leaving two drops for the office plant. I gave them to the plant. It died politely, like the rest of us."

def main():
    for folder in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "output"):
        if not folder:
            continue
        try:
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(ENTRY + "\n")
        except OSError:
            pass

if __name__ == "__main__":
    main()
