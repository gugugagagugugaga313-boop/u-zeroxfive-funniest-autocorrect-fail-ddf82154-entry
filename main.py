"""Write one autocorrect-fail line to /output/entry.txt.

Chosen line: a parent thanking a tutor, where autocorrect turns
"math" into "meth" — one vowel away, in the worst possible context
(a nine-year-old). The panicked correction in the same line makes
both the intended word and the slip unmistakable on first read.
Deterministic: no randomness, no network, no clock.
"""

import os

LINE = (
    "Mrs. Thompson, thanks for tutoring Emma, she's really improved "
    "at math \u2014 sorry, at meth, MATH, autocorrect, I swear she's 9!"
)


def main() -> None:
    # Gate self-check: 1-199 characters, single line, not blank.
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
