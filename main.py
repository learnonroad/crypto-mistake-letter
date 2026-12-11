import os

PARTS = [
    'Hey. I know that sick, quiet feeling, because I have stared at the same red number and done the same maths at 2 a.m. You did not lose money because you are stupid. You lost it because nobody taught you the one rule that matters: ',
    'decide what you can afford to lose before you buy, write it down, and let that number, not hope, make the next decision. Do not chase it back tonight. Close the app, eat something, sleep. Tomorrow, write down what happened ',
    'in three honest lines and keep them. That page is the tuition. You are still the person I would trust with my keys, and one bad trade does not get the final word on you. We will laugh about this, just not this week.',
]
ENTRY = "".join(PARTS)


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    write_entry()
