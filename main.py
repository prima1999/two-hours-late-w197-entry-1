import os

EXCUSE = (
    "Sorry boss, my alarm and I had a staring contest. "
    "It blinked first, then let me sleep two more hours out of respect."
)


def deliver():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(EXCUSE)


if __name__ == "__main__":
    deliver()
