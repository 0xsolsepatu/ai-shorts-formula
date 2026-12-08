"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes the compact, repeatable 30-second AI Shorts formula (279 chars)
to /output/entry.txt. The formula is a single fixed string: hook template
for the first 2 seconds, caption system, second-by-second retention map
applied beat by beat to "I Let My AI Farm a Testnet While I Slept",
tool chain with exact settings, and the loop into the next episode.
"""

import os

ENTRY = (
    "0-2s: black, red 03:30, VO 'It broke at 3:30—did I lose $?' "
    "Loop=what broke. "
    "CAP: w/w Anton wht low; $+time ylw=proof. "
    "MAP: 2-6 alarm 06:00, bal?; 6-18 02:00,03:30,05:00 1line; "
    "18-24 03:30 tx reverted; 24-30 bal shown, Q tonight?→ep2. "
    "TOOLS: Pika+CapCut, ElevenLabs, 1080x1920/30"
)


def main() -> None:
    # Self-gate: the sealed scorer only accepts 1-280 chars.
    if not 1 <= len(ENTRY) <= 280:
        raise SystemExit(f"entry is {len(ENTRY)} chars, outside the 1-280 gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
