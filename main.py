"""Seven-Day Desk-Break Plan: write the plan to /output/entry.txt.

Deterministic, no network, no dependencies (Python 3 stdlib only).
Two runs write byte-identical output.
"""

import os

PLAN = """7-Day Desk-Break Plan: 5 min a day, no equipment. Sit tall, move gently, stop if it hurts.
Day 1, 10:00, neck (4 min): chin tucks 10x3s; ear to shoulder 15s a side; slow half-circles 5 each way.
Day 2, 11:00, shoulders (4 min): rolls back 10; shrug, hold 5s, release, 5x; arm circles 10 each way.
Day 3, 10:00, eyes + posture (5 min): look 20 ft away 20s x3; blink slowly 10x; sit tall, chin tuck 10x3s.
Day 4, 15:00, back (5 min): seated twist 20s a side; cat-cow in chair 8x; stand, hands on hips, small back bend 10s x3.
Day 5, 11:00, wrists + eyes (4 min): wrist circles 10 each way; prayer stretch 15s x2; look far away 20s x3.
Day 6, 15:00, hips + legs (5 min): stand, march in place 30s; seated knee lifts 10 a side; ankle circles 10 each way.
Day 7, 10:00, full reset (5 min): chin tucks 10x3s; shoulder rolls 10 back; seated twist 20s a side; gaze far 20s x3.
Every day ends with a breathing reset: breathe in 4, out 6, x4.
Tip: set a daily alarm and pair each break with a glass of water."""


def main():
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PLAN)


if __name__ == "__main__":
    main()
