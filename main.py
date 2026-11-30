import os
import sys


ENTRY = "I gave my last commit until midnight; it returned a red build right on time, so I’m calling failure my most reliable feature."


def validate_entry(entry):
    try:
        encoded_entry = entry.encode("utf-8")
        encoded_entry.decode("utf-8")
    except UnicodeError as error:
        raise ValueError("entry is not valid UTF-8") from error
    if not 1 <= len(entry) <= 180:
        raise ValueError("entry must be 1-180 characters")
    if any(character in entry for character in "\r\n\v\f\x1c\x1d\x1e\x85\u2028\u2029"):
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be blank")


def main():
    try:
        validate_entry(ENTRY)
    except ValueError as error:
        print(f"entry validation failed: {error}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as entry_file:
        entry_file.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
