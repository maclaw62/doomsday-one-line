"""The End Is Nigh: deliver one doomsday prediction, in a single line."""

import os

PREDICTION = (
    "Scientists confirm the apocalypse is booked for Monday at 9 a.m., "
    "because even the end of the world refuses to work weekends."
)


def announce_the_end() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(PREDICTION + "\n")
    print(PREDICTION)


if __name__ == "__main__":
    announce_the_end()
