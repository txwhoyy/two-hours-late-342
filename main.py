"""Two Hours Late, One Perfect Excuse — entry program.

Writes one short text message to the boss after oversleeping two hours:
the panic is admitted first (overslept, exact leaving time), then a
ridiculous but believable obstacle takes over — the parking-gate arm
landed on the roof rack, and the attendant cannot lift it without a
second key from a kiosk that only opens at nine. The timestamped
ticket is the flustered proof a real worker would attach.
"""

import os

MESSAGE = (
    "Boss, I overslept, left 6:42, then parking-gate arm dropped on my "
    "roof rack; attendant needs second key from kiosk opening at nine. "
    "Timestamped ticket attached."
)


def main() -> None:
    # Collapse any stray whitespace so the gate sees exactly one line,
    # then hold the text to the bounty's own caps before writing:
    # 1-180 characters for the gate, 25 words max for the brief.
    message = " ".join(MESSAGE.split())
    assert 1 <= len(message) <= 180, len(message)
    assert len(message.split()) <= 25, len(message.split())
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(message)
    # The grader reads the file as another user; never leave it 0600/0660.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
