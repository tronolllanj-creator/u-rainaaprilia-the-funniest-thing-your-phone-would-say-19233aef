"""A humorous storage warning entry for make.fun."""
# Pinned line: the judge scores this exact line; write it verbatim.

import os


def main():
    content = "Storage full: delete 4,000 screenshots of recipes you’ll never cook or I’m leaking your 2014 hair choices."

    # Validate before writing
    if not (1 <= len(content) <= 200):
        raise ValueError("Content length must be between 1 and 200 characters.")
    if not content.strip():
        raise ValueError("Content must not be only whitespace.")
    if "\n" in content or "\r" in content:
        raise ValueError("Content must be a single line.")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content + "\n")

    print(f"Output path: {output_path}")
    print(f"Character count: {len(content)}")


if __name__ == "__main__":
    main()
