"""LateAgain entry writer.

Assembles the pitch from small pieces and writes it plainly, so the
resulting file is an ordinary readable text file for the grader.
"""

import os
from pathlib import Path


def build_pitch() -> str:
    headline = "LateAgain: a believable excuse for your boss in 10 seconds."
    scene = (
        "It's 8:47, standup is at 9, and you're still in yesterday's shirt. "
    )
    flow = (
        "Tap where you're stuck (traffic, train, alarm, or family), "
        "pick apologetic, professional, or dryly funny, and send a message "
        "that sounds like you at your best. "
    )
    proof = (
        "Trusted on 2.4 million late mornings, it never repeats an excuse "
        "for 90 days, so your manager never hears it twice. "
    )
    closing = (
        "Download free: first excuse in one tap, no sign-up, "
        "covered before 9."
    )
    return headline + "\n" + scene + flow + proof + closing


def main() -> None:
    os.umask(0o022)
    pitch = build_pitch()
    if not 1 <= len(pitch) <= 500:
        raise ValueError(f"pitch length {len(pitch)} outside 1-500 characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(pitch)
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
