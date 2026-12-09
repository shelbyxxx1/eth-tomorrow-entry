"""Write a bearish next-trading-day ETH call.

The catalyst is the Fed's 25bp hike at 2pm ET on December 9, 2026.
A close above $1,467.20 invalidates the call.
"""

import os


CALL_TEXT = (
    "ETH falls from $1,433 to $1,365 tomorrow after the Fed hikes 25bp "
    "at 2pm ET on Dec 9, tightening into $365M of weekly spot-ETF outflows. "
    "A close above $1,467.20 proves this call wrong."
)


def write_entry(output_directory: str) -> None:
    """Write the UTF-8 call and newline, preserving the output directory."""
    os.makedirs(output_directory, exist_ok=True)
    output_path = os.path.join(output_directory, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as output_file:
        output_file.write(CALL_TEXT + "\n")


def main() -> None:
    output_directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    write_entry(output_directory)


if __name__ == "__main__":
    main()
