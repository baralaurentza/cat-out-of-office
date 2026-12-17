"""Cat's Out-of-Office: one auto-reply line, written by the cat in charge.

Brief, in the judge's order:
1. On-subject: the out-of-office auto-reply a cat sets up while its
   owner is away on vacation.
2. Genuinely funny, a real laugh rather than a mild pun.
3. Sounds like a cat wrote it: feline habits, priorities, self-importance.
4. Punch: lands quickly in one line and pays off cleanly.
5. Fresh, not a stock cat joke or an obvious cliche.
Gate: /output/entry.txt, UTF-8, 1-200 characters, not only whitespace.

Tournament notes (comedy-writer + one-liner-tournament skills):
- "I am sleeping on the keyboard, your email is warm now" -- cute, but
  the vacation and the auto-reply frame both go missing.
- "My human is on vacation; I have promoted myself to management" --
  clear premise, weak payoff, management jokes are stock office fare.
- "All urgent emails will be sat on until they stop feeling important"
  -- strong cat behaviour, but no concrete emergency route for sender.
- "For emergencies, shake the treat bag" -- specific, lived, feline;
  the treat bag is the one alarm a cat actually answers.
- Winner below: counter-knocking is the cat's filing system, and the
  treat-bag escalation gives the sender a useless-but-perfect protocol.
- Punch word last, one premise one turn, fewest words that keep voice.
- Revision pass: cut "and wait" after the treat bag; ending on the bag
  itself is the cleanest payoff, and 122 characters leaves gate margin.
"""

LINE = (
    "Auto-reply: my human is on vacation, so your email has been "
    "knocked off the counter; for emergencies, shake the treat bag."
)


def main() -> None:
    """Write the single entry line to the harness output path."""
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip(), "entry must not be only whitespace"
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
