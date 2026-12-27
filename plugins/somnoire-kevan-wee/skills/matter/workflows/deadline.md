# Deadline

Outcome: a date with its rule, trigger and derivation.

1. Identify the event that starts time running and the document that proves its date. Log `trigger-confirmed`. If two events could apply, compute both and ask the lawyer to choose.
2. Use **sg-deadline** for Singapore procedural periods, limitation and deemed receipt. For an intellectual property office, use `ipatlas deadline`. For any other rule, stop and say that no tool covers it.
3. Save the output with its full derivation. Log `date-computed`.
4. Compare the rule used with the current official text. Log `rule-verified`, or `not-checked` if you could not open the text.
5. Consider court orders, agreed extensions, service outside the jurisdiction and holidays not yet published.
6. Follow [hand-over](hand-over.md).

**Reply:** the date first, then the rule, the trigger, the derivation, and every condition that would change it. Do not offer an estimated date when the tool cannot compute one.
