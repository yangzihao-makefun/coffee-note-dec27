# The two-drops coffee note is a tiny act of office warfare.
# Polite sting works best when the writer sounds reasonable
# for half a sentence and then reveals total commitment to
# the bit: naming the drops, adopting them, invoicing for
# their upbringing. Child support in coffee is the escalation
# that turns a complaint into a note people photograph.
# Family-friendly, under 180 characters, no names named.

from pathlib import Path

# Address the culprit directly; anonymous notes taped to a
# machine always start with "to whoever" and everyone knows.
address = "To whoever left two drops:"
adoption = "I have named them, raised them as my own,"
invoice = "and will be charging you child support in coffee."
note = f"{address} {adoption} {invoice}"

# The brief caps the note at 180 characters, so check it here
# rather than discovering a rejection after the deadline.
assert len(note) <= 180, len(note)
assert "\n" not in note

destination = Path("/output/entry.txt")
destination.parent.mkdir(parents=True, exist_ok=True)
destination.write_text(note + "\n", encoding="utf-8")

print(note)

# Revision note: a plain "please refill" draft had no sting.
# Adopting the two drops and invoicing child support escalates
# in three beats, and each beat is funnier than the last, which
# is exactly how a note on a coffee machine earns its audience.
