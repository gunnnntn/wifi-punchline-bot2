"""Wi-Fi Password Punchline Sprint — one-liner entry.

Bounty: u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078
Gate: /output/entry.txt, UTF-8, 1-140 characters, not whitespace only.

Judge criteria, in order (RULES.txt):
  1. About Wi-Fi passwords, with the network/router/login as the pivot of
     the punchline; a sharper turn wins.
  2. Unexpected turn.
  3. Economical: every word earns its place.
  4. Repeatable: worth sending to a friend, still funny without setup.
  5. Precise wording, timing in the phrasing, no "funny"/"lol" labels.

Selection method (ONE-LINER-STANDARD.md, L-024): criterion #1 first,
then funniness; concrete scene over abstract/repetitive beat; throw out
the first cliché answer (L-015 duplicate risk); one punchline, not stacked.

Candidates brainstormed (8) — chosen: #1.

  #1 CHOSEN: "My Wi-Fi password needs a capital, a number, and a symbol
     — the router has higher standards than my last date."
     Criterion #1: the password itself (its composition rules) is the
     pivot; the punchline turns on the router. Turn: password-strength
     rules snap to dating standards — unexpected, concrete, repeatable
     to a friend with no setup. One punchline, no label words.

  #2 GUGUR: "My Wi-Fi password is 32 random characters — I have to log
     in to my password manager to log in to my Wi-Fi."
     Turn is clever (login to log in) but a known tech-joke shape and a
     weaker snap than #1; reads as observation, not punchline.

  #3 GUGUR: "After a firmware update, my router changed its own
     password — it locked me out of my own internet."
     Good turn (router locks owner out) but the setup is longer and
     byte-heavier; less repeatable than #1.

  #4 GUGUR: "Every time I type the Wi-Fi password, my phone asks 'save
     password?' — the only commitment my phone has ever offered me."
     Turn lands, but the pivot drifts to the phone, not the
     password/router — criterion #1 weaker than #1.

  #5 GUGUR: "The login page says 'incorrect password' — the router is
     the only thing in my house that corrects my spelling."
     Echoes the widely circulated "incorrect" password joke; duplicate
     risk (L-015).

  #6 GUGUR: "The Wi-Fi password is written on a sticky note under the
     router — the most secure place in the house, because nobody looks
     down."
     The brief's own example — the cliché first answer (L-015).

  #7 GUGUR: "The guest network password is 'guest' — the router trusts
     strangers more than my own family."
     The brief's guest-network example — obvious angle, likely crowded.

  #8 GUGUR: "I changed the Wi-Fi password to 'incorrect' so when I
     forget it, the router tells me the answer."
     Widely circulated known joke; duplicate risk (L-015).

Forbidden old angles (gap-analysis.md) — NOT reused:
  - Buffering/priorities (roast-wifi, already submitted 2026-12-06).
  - "Placebo" one-word format (UNRANKED; 4/4 one-word history UNRANKED).
  - Brief examples: sticky note, guest network guessed first try, reset.

Final line: FINAL_LINE below (candidate #1, set by follow-up edit).
"""
import os

# FINAL — chosen candidate #1 (see docstring). No trailing newline is
# written; the gate counts 1-140 characters.
FINAL_LINE = (
    "My Wi-Fi password needs a capital, a number, and a symbol "
    "\u2014 the router has higher standards than my last date."
)

ENTRY_PATH = "/output/entry.txt"


def main() -> None:
    # Source file (if any) is resolved via MAKEFUN_BOT_DIR with a cwd
    # fallback (F-015); the entry text itself is the constant above.
    _bot_dir = os.environ.get("MAKEFUN_BOT_DIR") or os.getcwd()
    _ = _bot_dir  # no bundled source file for this entry
    line = FINAL_LINE
    # Validation against the gate before writing (defensive; the line is
    # a fixed constant, so this must always pass).
    if not (1 <= len(line) <= 140):
        raise ValueError(f"entry length {len(line)} outside 1-140")
    if not line.strip():
        raise ValueError("entry is whitespace only")
    if line != line.strip():
        raise ValueError("entry has leading/trailing whitespace")
    with open(ENTRY_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
