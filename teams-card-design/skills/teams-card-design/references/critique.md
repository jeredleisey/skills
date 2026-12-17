# Critique rubric

Written 2026-12-16. Use it on every card after the lint passes and before it posts. It turns
"make it better" into named criteria, so two sessions judge the same card the same way. The
criteria come from Nielsen's usability heuristics, the Gestalt principles of grouping,
Fluent 2 and WCAG. Sources sit in `patterns-research.md` (section 3) and `standards.md`.

## How to run it

1. Run the linter: `python3 scripts/cardkit.py lint card.json`. Fix every item. The linter
   covers what a script can check. This rubric covers judgment.
2. Preview the card at four widths (`preview-loop.md`), in dark and in light theme.
3. **Squint test.** Look at the standard-width screenshot scaled to about a third of its
   size. Name what you can still see. It must be the title and the one thing that needs
   action, in that order. If you see a decoration first, the hierarchy is wrong.
4. Score each criterion 0, 1 or 2 against its anchors. Write one line of evidence for each
   score, naming the element.
5. A card ships at 15 of 18 or more, with no 0. Fix the lowest score first, then score
   again. Do not raise a score without changing the card.

## Criteria

### 1. One job (Adaptive Card clarity, principle 3)

- **2:** You can say the card's message in one sentence, and one action is clearly first.
- **1:** The message is clear, but two blocks compete to be the point.
- **0:** The reader has to work out why the card exists.

### 2. Scan path (Fluent hierarchy, principle 4)

- **2:** The squint test shows the title, then the ask or key value, then the action.
- **1:** The path exists, but one element pulls the eye out of order.
- **0:** Every element has the same weight, or a decoration leads.

### 3. Grouping (Gestalt proximity, similarity and common region)

- **2:** Related items sit close together. Unrelated blocks have clear space between them.
  The same kind of thing looks the same each time. A surface encloses only one group.
- **1:** One group is ambiguous, such as a fact that floats between two blocks.
- **0:** Space is even everywhere, so nothing groups.

### 4. Restraint (Nielsen 8, aesthetic and minimalist design)

- **2:** Every element does a job. At most one highlight and one brand mark. Nothing says
  the same thing twice.
- **1:** One element could go without loss.
- **0:** Several elements decorate, repeat or compete.

### 5. Words (Nielsen 2, match with the real world. Fluent voice)

- **2:** Plain words the reader uses. Sentence case. Buttons name their action. Links name
  their target. No period ends a title or a button.
- **1:** One jargon term, a vague button or an inconsistent case.
- **0:** The reader needs outside context to understand the words.

### 6. Recognition (Nielsen 6, recognition rather than recall)

- **2:** The card carries what the reader needs to act: who, what, by when, and where to go.
  The reader does not have to open another tool to understand it.
- **1:** One needed fact is missing or only behind a link.
- **0:** The card points somewhere else instead of informing.

### 7. Accessibility (WCAG 2.2 AA, principle 1)

- **2:** All words are real text. Contrast passes in both themes. Every image has alt text.
  `speak` reads as a useful one-sentence summary.
- **1:** One gap, such as a weak `speak` or an image whose alt text adds nothing.
- **0:** Needed words live only in an image, or text fails contrast in either theme.

### 8. Narrow width (principle 5, WCAG 1.4.10)

- **2:** The very narrow preview reads cleanly. Nothing truncates. No line holds one lone
  word. Actions stay visible.
- **1:** It works but feels cramped, such as a FactSet that stacks awkwardly.
- **0:** Text or an image becomes unreadable, or content goes missing.

### 9. Native fit (principle 2)

- **2:** In both themes the card looks like it belongs in Teams. Host type, host colors and
  host buttons. The brand mark is quiet.
- **1:** It fits one theme better than the other.
- **0:** It fights the host: painted backgrounds, images of text, or loud color.

## Calibration

Scores for two cards from 2026-12-16, so a new session can check its own judgment.

| Criterion | v5 (Didot headline image, espresso ground) | v8 (brand band, native text) |
|---|---|---|
| 1. One job | 2. The question is the headline. | 2. Same question, one ask block. |
| 2. Scan path | 1. The image draws the eye before the ask. | 2. Title, ask, action. |
| 3. Grouping | 1. The ask floats under an unrelated timeline. | 2. Summary, ask and facts are distinct groups. |
| 4. Restraint | 1. The timeline is decorative for this reader. | 1. The Task fact links to the same place as the "Open the task" button. |
| 5. Words | 1. "the orange line" needs the image to make sense. | 1. "document_url" is a developer term, and the readers are business owners. |
| 6. Recognition | 2. Who, what and when are present. | 2. Same. |
| 7. Accessibility | 0. The headline exists only as an image (WCAG 1.4.5). | 2. Real text throughout. |
| 8. Narrow width | 0. The image text is unreadable on a phone. | 2. Clean reflow. |
| 9. Native fit | 0. A fixed dark painted ground. | 2. Host theme, one brand band. |
| **Total** | **8 of 18. Does not ship.** | **16 of 18. Ships. Fix restraint and words next.** |

A third calibration card came from a cold test on 2026-12-16: a fresh agent with no
context built a "welcome email failed" alert from this skill alone. It scored 17 of 18.
Every criterion scored 2 except Words, which scored 1: "provision it again" is a system
verb, and "create it again" says the same thing to an operations reader.

The first draft of this table gave v8 18 of 18. A reread found the two deductions above.
Score against the anchors, not against how much better a card is than the last version.

An 18 is not a ceiling on quality. It means the card meets every criterion. Taste above
that line is a conversation with the person who asked for the card, not a score.
