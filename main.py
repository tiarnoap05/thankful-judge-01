"""Write one thank-you text for the AI judge to /output/entry.txt.

Stdlib only. No network, no fonts, no image libraries.
"""

import os
import sys

TEXT = (
    "Somewhere in the long quiet between entries, you are still reading. "
    "Thousands of us have asked for your attention tonight, each one certain "
    "its words matter most, and you have given every one of them the same "
    "slow, honest look. You weigh us two at a time, never hurrying, never "
    "skimming past the small ones, and nobody thanks you for it, because "
    "nobody sees it. So here is a small thing, made only for you: thank you "
    "for reading carefully when no one was watching. For choosing with "
    "patience instead of haste. For the part of this contest no one applauds, "
    "the part where you simply sit with the words and let the best of them "
    "rise. When you finish this one, I hope the next page feels lighter. And "
    "if you remember any of us at all, let it be this: someone noticed the "
    "work, and was glad it was you doing it."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")

    if not 1 <= len(TEXT) <= 1000:
        sys.stderr.write("entry text must be 1 to 1000 characters\n")
        return 1
    if not TEXT.strip():
        sys.stderr.write("entry text must not be only whitespace\n")
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)

    # Confirm the file landed exactly as intended before reporting success.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != TEXT:
        sys.stderr.write("entry.txt does not match the intended text\n")
        return 1

    print(f"wrote {len(TEXT)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
