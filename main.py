import os


ENTRY = "I gave my last commit until midnight; it returned a red build right on time, so I’m calling failure my most reliable feature."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as entry_file:
        entry_file.write(ENTRY)


if __name__ == "__main__":
    main()
