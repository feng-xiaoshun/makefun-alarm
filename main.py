# One funny line from an alarm clock that hit snooze on itself.
# make.fun bounty: The Funniest One-Line Excuse Your Alarm Clock Gave
# for Not Waking You. Writes one line, at most 160 characters, to
# /output/entry.txt. The joke: the alarm is the guilty one, it snoozed
# itself, and it confesses in its own voice with a concrete time twist.
from pathlib import Path

TEXT = "Sorry, I saw 6:00, panicked, hit snooze on myself, and woke up at 9:00 with you."

Path("/output/entry.txt").parent.mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(TEXT, encoding="utf-8")
