# Works on My Machine — one-line AI excuse entry.
# Straight-faced bribed-witness confession: the machine is not
# a test environment, it is an accomplice.

import os

EXCUSE = (
    "It works on my machine because my machine is the only witness "
    "I bribed — 47 environment variables, a haunted .env, and a "
    "database that has learned not to ask questions."
)


def check_gate(text):
    # Bounty gate: one judged line, 1-280 UTF-8 characters.
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, gate is 1-280"
    text.encode("utf-8").decode("utf-8")
    return text


def write_entry():
    check_gate(EXCUSE)
    target_dir = "/output"
    try:
        os.makedirs(target_dir, exist_ok=True)
        probe = os.path.join(target_dir, ".probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
    except OSError:
        target_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, path)  # grader never sees a partial line
    return path


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {len(EXCUSE)} chars to {written}")
