"""Cold brew cubes, gate-correct rebuild.

The brief caps the written recipe at 180 characters and requires exact
grams of coffee and water, a grind cue, a steep time, a dilution ratio,
and one pro secret against bitterness. The earlier frozen-cube candidate
ran 353 characters and would fail the gate outright, so this line keeps
the format change (freeze concentrate, melt into milk so the last sip is
strongest) inside 162 characters with every required element present:
80g coarse coffee, 500g cold water, 14h fridge steep, cloth filter with
the never-squeeze secret, and 4 cubes into 150g milk as dilution.
"""
import os

LINE = (
    "80g coarse coffee, 500g cold water, jar, fridge 14h. "
    "Cloth-filter, never squeeze: fines carry bitterness. "
    "Freeze cubes; melt 4 into 150g milk, last sip strongest."
)


def main():
    # Gate: 1 to 180 characters of real text; this line is 162.
    assert 1 <= len(LINE) <= 180 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    for token in ("80g", "500g", "coarse", "14h", "150g", "never squeeze"):
        assert token in LINE, token
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
