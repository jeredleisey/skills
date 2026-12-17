# Foundations: principles and tokens

Written 2026-12-16. The principles say why. The tokens say how, as named roles that map onto
Adaptive Card properties. Components in `scripts/cardkit.py` use the tokens, never raw
sizes, so the whole system changes in one place. Sources sit in `standards.md`.

## Principles

Every rule, component and pattern traces back to one of these. When two conflict, the one
higher in the list wins.

1. **Accessible by construction.** Every reader can perceive and act on the card: real
   text, 4.5:1 contrast, alt text, reflow at phone width. This comes first because a card
   that some readers cannot read has failed for them, however it looks. (WCAG 2.2 AA)
2. **Native first.** The host owns type, text color, buttons and theme. Use its parts well
   rather than painting over them. A card that fights Teams looks like an advertisement.
   (Fluent 2, Adaptive Card guidance)
3. **One job per card.** One message and one primary action. Everything else supports it or
   goes behind a disclosure. (Adaptive Card design best practices: clarity, hierarchy)
4. **Scannable in two seconds.** The eye lands on the title, then the ask, then the action.
   Build that path with weight and space, not size and color. (Butterick, Fluent hierarchy)
5. **Narrow first.** Design at phone width, then let the card grow. The reverse fails.
   (Microsoft's Teams card design page)
6. **Quiet brand.** At most one brand mark identifies whose card it is. It never carries
   information. (`brand-layer.md`)

## Type tokens

The Teams host has four real sizes. Five roles use them. Do not add a sixth role.

| Token | Card properties | px (host) | Fluent role | Use for |
|---|---|---|---|---|
| `display` | `size: ExtraLarge`, `weight: Bolder` | 24 | Title 3 | The card title, when the card has one big idea |
| `title` | `size: Large`, `weight: Bolder` | 18 | Subtitle 1 (near) | A title on a dense card, or a section head |
| `label` | default size, `weight: Bolder` | 14 | Body 1 Strong | The lead line of a block, a list item name |
| `body` | default size and weight | 14 | Body 1 | Sentences |
| `meta` | `size: Small`, `isSubtle: true` | 12 | Caption 1 | Context, dates, owners, the line above a title |

- Use one of `display` or `title` per card, not both.
- `Medium` and `Lighter` have no token, because `Medium` equals `Default` in Teams and
  `Lighter` is weight 200.
- Every text token sets `wrap: true`.

## Space tokens

Fluent's scale is built on 4 px. The host spacing names land on it.

| Token | `spacing` value | px | Use between |
|---|---|---|---|
| `none` | `None` | 0 | Two lines that are one unit, such as a label and its value line |
| `tight` | `Small` | 8 | The meta line and the title, a label and its sentence |
| `related` | `Default` | 12 | Items in one list |
| `group` | `Medium` | 16 | Two related blocks, such as the body and the facts |
| `section` | `Large` | 20 | Two different blocks, such as the summary and the ask |

Space does the grouping. Use a separator only between list items that would otherwise blur.

## Surface tokens

A surface is a Container `style`. Its meaning comes from Fluent's color roles.

| Token | `style` | Meaning | Limit |
|---|---|---|---|
| `base` | none (default) | The card itself | n/a |
| `quiet` | `emphasis` | A related group set apart, such as a list | Any number, used with restraint |
| `highlight` | `accent` | The one thing a person must act on | One per card |
| `good` | `good` | A success status | Only for status, with an icon and a label |
| `caution` | `warning` | A caution status | Only for status, with an icon and a label |
| `danger` | `attention` | A failure or blocker | Only for status, with an icon and a label |

Measured in Teams desktop on 2026-12-16: in dark theme `accent` draws navy and the status
styles draw strong tints. In light theme every fill turns pale, and `accent` nearly
matches the white card. So the `highlight` and status tokens always come with a frame:
`showBorder` and `roundedCorners`, plus a filled icon. The `quiet` surface needs no frame,
because quiet is its job.

### Choosing a status

Pick by what the reader must do, not by how bad the event sounds.

| Status | When | Example |
|---|---|---|
| `danger` | Something is broken or blocked now, and a person must act to unblock it | A supplier cannot sign in until somebody recreates the account |
| `caution` | Something is degraded or waiting, and it may clear without action, or action can wait | A request has waited two days on an outside party |
| `good` | Something finished as intended | A supplier moved to approved |

If no person needs to act, the card most likely needs no status block at all.

### Naming an action

A card's buttons open links. The action itself happens on the page they open. So name the
button for what it opens when the page does more than one thing ("Open accounts"), and
for the act when the page does one thing ("Review" for a single approval page). Put the
act in the sentence above the button ("To fix it, delete the account and create it
again"), so the reader knows what to do when the page opens.

## Text color tokens

| Token | Properties | Use |
|---|---|---|
| `ink` | default | All text by default |
| `quiet ink` | `isSubtle: true` | Meta text |
| `link` | markdown link | Anything a reader can open |

Never use `Good`, `Warning` or `Attention` as a text color for a sentence. They fail
contrast in at least one theme (see `standards.md`, section 2.6). Status is a surface plus
an icon plus a word.

## Brand token

| Token | What | Rule |
|---|---|---|
| `brand band` | Bleeding Container, brand color background, logo 150 px, both from the local config | First element, at most once. None when the config sets no brand |

## Icon tokens

Use Fluent icons through the `Icon` element or `iconUrl` on an action. Check each name
against the icon catalog before you use it. A wrong name drops the icon and leaves a gap.
The verified names live in `patterns-research.md`, section 4.
