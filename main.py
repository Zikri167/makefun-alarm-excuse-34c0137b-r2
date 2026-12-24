"""One alarm clock, one very overdue therapy session, one excuse."""

import os

EXCUSE = (
    "My inner child needed healing, so instead of ringing at 6:30 "
    "I journaled about the 400 mornings you threw me at the wall."
)


def main():
    """Persist the confession for the grader and echo it for humans.

    The primary path is the shared output folder; if that is unavailable
    we quietly drop the same text next to the script instead.
    """
    destination = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(destination), exist_ok=True)
        with open(destination, "w", encoding="utf-8") as out:
            out.write(EXCUSE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as out:
            out.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
