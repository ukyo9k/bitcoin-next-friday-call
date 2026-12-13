"""One exact Bitcoin price call for Friday, Dec. 18, 2026, with one reason.

Grounding (checked Dec. 13, 2026): BTC traded near $48,400 after a roughly
10% weekly rebound, while the Bank of Japan was widely expected to raise
rates on Friday, Dec. 18 itself. A yen-funding squeeze that day is the
single sharpest dated catalyst, so the call sits below spot: leveraged
carry positions trim liquid crypto before less liquid risk.
"""

import os

LINE = (
    "Bitcoin closes Friday, Dec. 18 at $46,850: the Bank of Japan's expected "
    "hike that day tightens yen funding and forces carry trades to trim crypto first."
)


def verify(line):
    assert line == LINE
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line and "\r" not in line
    assert "  " not in line
    assert line == line.strip()
    line.encode("utf-8")  # must be valid UTF-8 text
    return line


def main():
    verify(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
