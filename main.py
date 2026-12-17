"""One Line: The Funniest Excuse for Being Late to Work (gate 140 chars).

Excuses rehearsed in the mirror:
  - Snooze button won a custody battle -- solid, heard in the wild before.
  - GPS promised twelve minutes, blankets promised otherwise -- relatable.
  - Bed filed an appeal; the court of blankets ruled I stay -- a tiny
    legal drama with a verdict, easy to say to a manager with a grin.
  - Alarm clock unionised and demanded weekends -- topical, wordy.
  - Left on time in a dream, traffic there was awful -- dream logic again.
  - My house keys hid out of solidarity with my motivation -- two jokes
    fighting in one line.
The blanket court wins on freshness: setup, ruling, sentence served.
"""

import os

EXCUSE = "I wasn't late leaving — my bed filed an appeal, and the court of blankets ruled I stay."


def gate(line: str) -> None:
    # Single line inside the tight 140-character gate.
    assert "\n" not in line
    assert 1 <= len(line) <= 140, len(line)
    assert "late" in line


def main() -> None:
    gate(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
