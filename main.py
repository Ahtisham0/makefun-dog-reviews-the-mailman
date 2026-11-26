"""The Dog Reviews the Mailman.

One funny one-line review, written by the dog himself, about the
mailman who visits every day. The program writes the review to
/output/entry.txt, the single text the judge reads.
"""

import os

# The review: one star, because the service never improves, but the
# dog keeps showing up for the chase anyway.
REVIEW = (
    "One star: great daily cardio \u2014 he knocks, I bark, he flees "
    "\u2014 but in six years of visits he has never delivered a single "
    "treat to me, the dog."
)


def main():
    """Write the review to /output/entry.txt, exactly one line."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
