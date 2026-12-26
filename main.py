import os

LINE = (
    "Stir 1 cup flour, 1 cup buttermilk, 1 egg and 1 tsp baking powder. "
    "Leave pea-size lumps. Rest 10 min. Cook in a medium-hot pan. "
    "Flip when bubbles pop and leave holes (o O o)."
)


def main():
    # Gate: one line, at most 200 characters, no title or list.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
