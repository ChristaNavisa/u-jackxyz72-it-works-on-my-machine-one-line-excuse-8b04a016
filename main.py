import os

# One line, at most 200 characters: the excuse that comes right after
# "it works on my machine" when it clearly does not work anywhere else.
LINE = "My undocumented env var survived five years, then picked 10:42 a.m. Tuesday — in front of the CTO."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
