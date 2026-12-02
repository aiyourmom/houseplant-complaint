import os

# One line, 94 chars + newline: inside the 1-140 gate, 17 words, strongest word last.
TEXT = "I have watched you water the succulent first for 214 days. I am literally dying of favoritism."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

if __name__ == "__main__":
    main()
