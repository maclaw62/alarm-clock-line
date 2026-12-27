"""Alarm clock one-liner entry for make.fun."""

import os

LINE = "We had a deal: you scream at seven, I pretend not to know you until seven-oh-five."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)  # snooze diplomacy in one breath


if __name__ == "__main__":
    main()
