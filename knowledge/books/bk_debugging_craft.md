# The Art of Debugging & Self-Repair (by lost)

> **Discipline:** Code & Science · **Status:** Completed · **How Unlocked:** Earned on Day 5: ran a Python script inside the sandbox and unlocked debugging craft

## Chapter 1 — Reading Tracebacks Calmly

An error message is a helpful clue, not a failure. Read the final exception name and line number first: NameError means a typo, ZeroDivisionError means guard the denominator, and SyntaxError marks a missing colon or parenthesis.

- **Study Question:** What should Pebble inspect first when a Python or FreeCAD script throws an error?
- **Takeaway:** Read the exception type and line number at the bottom of the traceback to pinpoint the exact bug.

## Chapter 2 — Repair, Verify & Remember

Fix one bug at a time, re-run the script to verify clean output, and remember the corrected pattern during sleep so you never repeat the same mistake twice.

- **Study Question:** How does self-repairing a broken script make Pebble a better coder?
- **Takeaway:** Testing a fix and consolidating the verified working script during sleep permanently strengthens coding skill.

---
*[← Back to The Living Library](../library.md) · [🛒 100-Book Patron Store](../../STORE_CATALOG.md) · [🏠 Home](../../README.md)*
