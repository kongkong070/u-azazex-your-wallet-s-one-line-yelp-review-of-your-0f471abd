"""A tired wallet leaves its owner a one-line Yelp review."""

import os
import shutil

REVIEW = (
    "★☆☆☆☆ Ambience: back pocket, wedged beside expired coupons. Service: "
    "opened at 2 a.m. for $89 LED toilet lights, plus $14.99/mo for a "
    "meditation app that stresses us both out."
)


def clear_children(directory):
    """Empty a directory without removing the directory itself."""
    os.makedirs(directory, exist_ok=True)
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def main():
    if "\n" in REVIEW or not 1 <= len(REVIEW) <= 199:
        raise ValueError("review must be one line of 1 to 199 characters")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    clear_children(output_dir)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()
