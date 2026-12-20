import os

# The joke works because the alarm clock has already given up after five screams,
# the human negotiates with a pillow instead of getting out of bed, and the shared
# surrender is reframed as being late "with confidence" rather than in a panic.
ENTRY_TEXT = (
    "that's it. i've screamed five times, you've bargained with a pillow, "
    "and now we're both going to be late with confidence."
)


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
