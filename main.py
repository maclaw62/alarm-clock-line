"""One line said to an alarm clock at seven in the morning."""

import os

LINE = (
    "We had a deal: you scream at seven, I pretend not to know you "
    "until seven-oh-five."
)


def main() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # five borrowed minutes, interest paid in grumbling


if __name__ == "__main__":
    main()
