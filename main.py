"""Funniest 3 AM Trading Bot Status Line — one-line entry for make.fun.

Writes a single short status line (1-140 characters) to entry.txt in
MAKEFUN_OUTPUT_DIR (default /output) and prints it.
"""

import os

# One line, 1-140 chars: specific overnight detail, then the punchline.
LINE = (
    "3:04 AM: down 8%, averaged down twice, renamed the liquidation "
    "price 'Kevin', and Kevin is getting closer. Sleep tight."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
