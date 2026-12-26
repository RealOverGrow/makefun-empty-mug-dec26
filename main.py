"""Empty mug refill text: writes the entry line to $OUTPUT_DIR/entry.txt."""

import os

LINE = (
    "214 mornings I held your coffee, Dave. It is 3 PM, I have been dry "
    "since 11:42, and you just lifted me hoping. Refill me or I hold "
    "pens for Priya."
)


def main():
    data = LINE.encode("ascii")
    assert 1 <= len(data) <= 153, len(data)  # gate: under 159 chars, minus 5
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
