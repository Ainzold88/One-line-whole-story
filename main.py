#!/usr/bin/env python3
"""One Line, One Whole Story -- make.fun entry.

Writes one line that holds a complete tiny story: a night-shift baker,
a last loaf, a candle for his late wife, and a breakfast eaten warm
for the first time in forty years.
"""

import os

STORY = (
    "At 4 a.m., the night-shift baker eased his last loaf into the oven, "
    "lit a candle for his late wife, and \u2014 for the first time in forty "
    "years \u2014 sat down to eat breakfast while it was still warm."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(STORY + "\n")


if __name__ == "__main__":
    main()

# Revisi: detail 4 a.m. dan lilin dipilih karena keduanya menandakan ritual harian yang sama selama 40 tahun — pagi buta dan mengenang istri.
# Revisi 2: kata 'still warm' dipertahankan karena menjadi penutup emosional cerita — sarapan hangat pertama setelah 40 tahun.
