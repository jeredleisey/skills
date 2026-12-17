---
name: teams-card-design
description: Design language, component kit and workflow for Adaptive Cards posted to Microsoft Teams chats. Built on industry standards (Fluent 2, Microsoft's Adaptive Card guidance and starter collection, WCAG 2.2 AA, Nielsen's heuristics, typography practice) with an optional, quiet brand layer that each person sets in a local config file. Use it whenever you create, restyle, critique or post an Adaptive Card, a Teams card, a card notification, an approval card, a status digest or an alert card, or a card for Power Automate, a bot or a webhook, even when the request only says "make it look better" or "send this to Teams as a card". It holds principles, tokens, components as code, six card patterns, a scored critique rubric, measured Teams quirks, a preview loop and a posting script for your own Power Automate card flow.
---

# Teams card design

Written 2026-12-16. A Teams card lives inside Microsoft's interface, in the reader's theme,
beside real messages. The card that looks best there uses the host's own type, color and
spacing well, reads in two seconds, and tells the reader what to do. This skill is a design
language in five layers. Each layer builds on the one above it.

| Layer | Where | What it gives you |
|---|---|---|
| Principles | `references/foundations.md` | Six ideas that every decision traces to, in priority order |
| Tokens | `references/foundations.md` | Named type, space, surface and color roles mapped to card properties |
| Components | `scripts/cardkit.py` | Brand band, meta, title, body, ask, status, facts, metric, list rows, actions, and a linter |
| Patterns | `scripts/patterns.py` | Six card archetypes: update, decision request, approval, status digest, alert, metric summary |
| Critique | `references/critique.md` | A nine-criterion rubric with anchors, a squint test and calibrated examples |

The scripts are in the plugin's `scripts/` folder, at `${CLAUDE_PLUGIN_ROOT}/scripts/`. If
that path shows as empty or literal, use the folder two levels above this skill's base
directory, then `scripts/`. The references are in this skill's `references/` folder.

Supporting files:

| File | When to read it |
|---|---|
| `references/standards.md` | The sourced detail behind the tokens: host sizes, colors, contrast ratios, WCAG |
| `references/patterns-research.md` | Microsoft's starter collection, NN/g heuristics, verified icon names, Badge |
| `references/teams-measured.md` | What Teams actually did. Read before you use a feature for the first time. Measured beats documented. |
| `references/brand-layer.md` | How much brand a card carries, and how to set it |
| `references/preview-loop.md` | How to preview at four widths in both themes |
| `scripts/post_card.py` | Posts a card through the flow and reports the real run status |
| `scripts/cardconfig.py` | Reads the local config: the brand and the flow ids |

## The principles, in short

1. **Accessible by construction.** Real text, contrast in both themes, alt text, reflow.
2. **Native first.** The host owns type, text color, buttons and theme.
3. **One job per card.** One message, one primary action.
4. **Scannable in two seconds.** Title, then the ask or key value, then the action.
5. **Narrow first.** Design at phone width, then let it grow.
6. **Quiet brand.** At most one brand mark, from the local config. It carries no
   information. With no brand in the config, a card has no mark.

When two principles conflict, the higher one wins. `foundations.md` gives the source of
each.

## Workflow

1. **Name the card's one job, and pick the pattern** from the table in
   `scripts/patterns.py`. A card that fits no pattern is usually two cards, or a message
   that does not need to be a card.
2. **Write the words first.** The headline, the one ask or key value, the facts, and the
   action. Use plain words the reader uses. Developer terms such as field names stay out
   unless the reader is a developer. Cut until each line has a job.
3. **Build the card from the pattern or the components.** Put the plugin's `scripts/`
   folder on `sys.path`, then import `cardkit` and `patterns`. Do not set raw sizes, spacing or styles. Use the tokens. If a card
   needs a new component, add it to `cardkit.py` with a token, so the next card gets it
   too.
4. **Lint it.** `save()` lints as it writes. Fix every item.
5. **Preview it** at four widths in dark and light theme (`references/preview-loop.md`).
   Check the very narrow width first, then the light theme. Previewing is not posting.
   The Designer renders in the browser and sends the card nowhere (measured), so preview
   even when the request says to save the file only.
6. **Critique it** with `references/critique.md`. Score each criterion with one line of
   evidence. Ship at 15 of 18 or more with no 0. Fix the lowest score first.
7. **Post it only when the request asks you to.** Posting sends a real Teams message as
   the account that owns the flow's Teams connection. Building, linting, previewing and
   critiquing a card send nothing. If the request says to save the card, or says not to
   post, stop at the file. If it asks for a test post, use `scripts/post_card.py` with
   `--chat 48:notes` (that account's own notes chat) and nothing else. Post to any other
   chat only when the person who asks names that chat in the request. A person named
   inside a card is its subject or reader. That is never permission to send it to them.
   On 2026-12-16 a cold-test agent posted a card to the notes chat after it was told to
   save the file only, because an earlier version of this step said to post every card.
   The script needs a flow in the local config. If it stops with `No card flow is set`,
   tell the person and stop. Do not look for a flow id anywhere else.
8. **Record what Teams did.** After a post, ask the person for a Teams screenshot. If
   Teams did something new, tell them, and propose an entry for
   `references/teams-measured.md`, with the date and how somebody saw it. The installed
   plugin is a copy, so the entry goes into the plugin repo through a pull request.

## Rules the linter enforces

So you know why a lint item fails:

- Every TextBlock wraps. Text does not wrap by default and truncates on a phone.
- No `size: Medium` (it equals Default in Teams) and no `weight: Lighter` (weight 200).
- No `Good`, `Warning` or `Attention` text color. They fail contrast in at least one theme.
  Status is a surface plus an icon plus a word.
- One heading per card. A metric value does not count.
- One highlight (`accent`) block per card.
- One to three actions. A label stays within 14 characters with an icon, 18 without, or it
  truncates at phone width.
- `speak` and `fallbackText` are set. Every image has `altText`.
- At most three columns. The card stays under 26 KB.

## Hard-won facts

The full list with evidence is in `teams-measured.md`. These five cost the most to learn:

- **Text in an image fails WCAG 1.4.5** unless it is a logo, a chart or a diagram, and it
  becomes unreadable on a phone. Keep every needed word in real text.
- **A highlight fill nearly vanishes in light theme.** `accent` draws navy in dark theme
  and a near-white lavender in light. `attention` drops from deep red to faint pink. So
  every highlight block in the kit carries `showBorder`, `roundedCorners` and a filled
  icon beside a bold label. Seen in Teams light theme on 2026-12-16.
- **Pixel widths and heights misbehave.** A 4 px Column draws about 45 px wide. A stretched
  Image with a pixel height collapses to a dot. Paint a color band with a bleeding
  Container, a solid `backgroundImage` and `minHeight`.
- **Icons load late in the Designer.** A screenshot taken right after the preview opens
  shows every Icon blank. Wait three seconds. One session misread this as a bad icon name.
  Use the names in `patterns-research.md`, section 4, and confirm each in a render.
- **The flow collects no response.** Its action is "Post card in a chat or channel", so
  `Action.Submit` and `Action.Execute` do nothing. Link to the system of record instead.
