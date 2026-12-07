"""Entry for make.fun 'The 2027 Chaos Forecast Open'.

Writes one forecast line to /output/entry.txt: a concrete, photographable
scene rather than an abstraction. By March 2027 the bread queue (prices,
scarcity) has grown so long that a secondary market forms inside it —
the man at the front is selling his place. The chaos is believable as
economics and the image lands in one hearing.
"""

import os

LINE = (
    "By March 2027 the bread queue will be long enough that the man at "
    "the front is selling his place in it."
)
assert 1 <= len(LINE) <= 140


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
