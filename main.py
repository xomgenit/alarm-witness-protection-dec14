"""Alarm clock excuse one-liner entry.

Drafts considered:
1. I rang at seven; you negotiated like a hostage negotiator, so I
   accepted your terms: silence, darkness, diplomatic immunity.
   (clean, but the negotiation gag is familiar)
2. My batteries died of embarrassment after the ninth snooze.
   (short, only one turn, no second payoff)
3. Witness protection as a toaster after nine snoozes, a throw at
   the wall, and being blamed in the group chat.
   (specific grievances, absurd new identity, deadpan ending)
"""

import os

LINE = (
    "I watched you snooze me nine times, throw me at the wall, "
    "then blame me in the group chat, so today I entered witness "
    "protection as a toaster: silent, face-down, legally dead "
    "until noon."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
