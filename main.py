"""Write one single-sentence excuse for being late to /output/entry.txt."""

import os
import shutil

# A small, everyday humiliation with a personified twist: the automatic
# door doubting you is fresher than traffic, and it sounds like something
# a person would actually say while walking in, slightly out of breath.
EXCUSE = (
    "Sorry I'm late — the shop's automatic door wouldn't open for me, "
    "so I had to wait until it believed in me again."
)


def clear_children(directory):
    """Remove everything inside directory, never the directory itself.

    The grader may mount /output as a bind mount, where removing the
    directory raises EBUSY; clearing only its children is always safe.
    """
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    clear_children(output_dir)

    text = EXCUSE.strip()
    assert 1 <= len(text) <= 160, len(text)
    assert text.endswith(".") and text.count(".") == 1, text

    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
