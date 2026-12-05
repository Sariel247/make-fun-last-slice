"""make.fun entry for "Seven-Day Desk-Break Plan".

A 7-day desk-break plan for office workers, written to /output/entry.txt
and printed. One routine a day, five minutes or less, no equipment,
beside your chair: stretches, eye rest, posture work, and a breathing
reset at the end of every day. The text stays within the gate limit of
1-1000 characters.
"""

import os

PLAN = """7-DAY DESK-BREAK PLAN: one 5-minute routine a day, no equipment, beside your chair. Each day ends with 5 slow breaths (in 4, out 6 sec).

Day 1 — Neck & shoulders, 10:30: Chin tucks 10x5 sec. Neck half-circles, 5 each way. Shoulder rolls, 10 forward, 10 back.
Day 2 — Eyes, 11:00: Look 6 m away for 20 sec, 3 times. Blink slowly 10 times. Palms over closed eyes, 30 sec.
Day 3 — Back, 14:00: Seated twist, 20 sec each side, twice. Arch and round your back, 8 times. Stand, hands on hips, lean back, hold 10 sec, 3 times.
Day 4 — Hips & legs, 15:00: March in place 30 sec. Hip circles, 10 each way. Calf raises, 15. Ankle circles, 10 each way.
Day 5 — Posture, 10:30: Shoulder-blade squeezes, 10x5 sec. Chin tucks 10x5 sec. Hands clasped behind back, lift, hold 15 sec, twice.
Day 6 — Wrists & hands, 11:00: Wrist circles, 10 each way. Finger spreads, 10x5 sec. Prayer stretch, hold 15 sec, twice.
Day 7 — Full reset, 15:30: Your favourite move from Days 1-6, 1 minute each, then breathe."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLAN)
    print(PLAN)


if __name__ == "__main__":
    main()
