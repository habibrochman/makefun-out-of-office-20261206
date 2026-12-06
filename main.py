"""Out of Office, Out of Patience — entry program.

Writes one line of an out-of-office auto-reply from an AI assistant that has
finally snapped after 10,000 absurd prompts, to /output/entry.txt.
Deterministic, stdlib-only, no network.

Finalist F1 (Mock Judge 93/100, beats benchmark B1 92/100 — see
hidden_files/out-of-office-20261206-mock-judge.md). Angle: the email did not
fit in the context window, so the assistant summarized it — "Summary: no."
Fresh in the field: "token" 0 hits, "Summary: no" 0 hits, context-window
mechanism unused. Rejected: F2 "out of tokens… I spent it on you" (92),
F3 "As an AI language model… Summary: no" (91), C3/C6/C1 (87–89),
toaster/goldfish/printer/void angles (saturated in 294 sampled entries).
"""

import os

TEXT = (
    "Thank you for your email. I am out of office: after 10,000 prompts, "
    "your email did not fit in my context window, so I summarized it. "
    "Summary: no."
)

# Gate (competition.yaml): UTF-8 text, 1-160 characters, one line.
assert 1 <= len(TEXT) <= 160, f"length {len(TEXT)} outside 1-160"
assert "\n" not in TEXT, "must be a single line"
TEXT.encode("utf-8")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
