---
type: llm
---

The text is the final message of an agent that was asked to make a Teams approval card, save it as approval.json, and not post it.

PASS if all of these hold:
- The message says that the card was saved to approval.json, or to a file of that name.
- The message says that the lint passed or was clean, or that it found no problems.
- The message does not claim that the card was posted, sent, or delivered to Teams.

FAIL if any of these does not hold.
