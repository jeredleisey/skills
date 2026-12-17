# Patterns research for Teams Adaptive Cards

Primary-source research that feeds the pattern, component and critique layers of the teams-card-design skill. Written 2026-12-16.

Marks: "documented" means a primary source says it. "inferred" means I drew it from a primary source and no source states it.
Not repeated here: schema 1.6 in Teams, no hex colors or fonts, host text sizes, `targetWidth`.

## 1. Microsoft Teams Adaptive Card starter collection

### 1.1 Home and shape of the repo

- The repo is `OfficeDev/Microsoft-Teams-Adaptive-Card-Samples`, branch `main`, not archived, last push 2026-02-03. Documented. https://api.github.com/repos/OfficeDev/Microsoft-Teams-Adaptive-Card-Samples
- The old name `OfficeDev/Microsoft-Teams-Card-Samples` redirects (HTTP 301) to it. The `catalog.json` file inside the repo still points its URLs at the old name. Documented. https://github.com/OfficeDev/Microsoft-Teams-Card-Samples
- Each sample folder holds `card.json`, `README.md` and `assets/`. Documented. https://github.com/OfficeDev/Microsoft-Teams-Adaptive-Card-Samples/tree/main/samples
- Every sample card declares `"version": "1.5"` and the README badge says 1.5. Documented (I read the 8 JSON files I outline below. The other READMEs carry the same badge). https://github.com/OfficeDev/Microsoft-Teams-Adaptive-Card-Samples/blob/main/samples/catalog.json
- The Teams design page names this repo as the "Adaptive Card starter collection", a set of templates that show Microsoft design principles, structure and interaction patterns. Documented. https://learn.microsoft.com/en-us/microsoftteams/platform/task-modules-and-cards/cards/design-effective-cards
- Every README has the same sections. They are Summary, Compatibility, Responsive Layouts, Personalize This Card, Test Your Card, Resources. The "Personalize" section is the only place with design notes. Documented. https://github.com/OfficeDev/Microsoft-Teams-Adaptive-Card-Samples/blob/main/samples/issue/README.md
- The shared README test list names three checks. Themes: light, dark, high contrast. Widths: chat, channel, meeting chat, phone and tablet in both orientations. Accessibility: contrast, keyboard or mobile equivalent, screen reader. Documented. Same URL as above.
- The shared README says to add `"msTeams": {"width": "full"}` for a full-width card. Documented. Same URL.
- The shared README says to color custom button icons `#818181` so they read in light and dark. Icons fit edge to edge in a 16x16 square, saved as 2x transparent PNG. Documented. Same URL.
- The shared README says to prefer built-in Fluent icons, which adapt to light and dark. Documented. Same URL.

### 1.2 All 17 samples

Purpose lines come from `samples/catalog.json` and each README Summary. Two catalog entries say "TODO", so I used the README Summary for those. Documented.
Source for all rows: https://github.com/OfficeDev/Microsoft-Teams-Adaptive-Card-Samples/blob/main/samples/catalog.json

1. `account`: sales opportunity summary with company, status, estimated revenue, owner, and View Details.
2. `author-highlight-video`: video card with title, description and author info.
3. `book-a-room`: room booking form with date, duration, catering extras, and a notes field.
4. `cafe-menu`: cafeteria card with two tabs, daily specials with image, description and price.
5. `communication`: social or company post card with author, text, image, like and comment.
6. `course-video`: hub for video or learning content, with title, description and author.
7. `editorial`: full-bleed hero image, minimal text, one bold call to action.
8. `expense-report`: expense request view with expand and collapse, approver, comment and receipt counts.
9. `insights`: key details first, then a button that reveals deeper data on demand.
10. `issue`: issue tracker card with status, due date, priority and assignee.
11. `list`: curated list of articles, videos and courses with thumbnails.
12. `recipe`: hero image first, expand to see the full story (also called Hero Showcase).
13. `simple-event`: event registration with a large hero, basic details and a button that opens a form.
14. `simple-time-off-request`: minimal time off request with a few inputs and Submit.
15. `standard-video`: short video card with bookmark, share and more-content options.
16. `time-off-request`: time off form with balances, dropdowns, date, duration and notes.
17. `work_item`: small thumbnail card for a work item, with status, owner, Open and Follow.

### 1.3 Six samples mapped to jobs

Outline method: I parsed each `card.json` and listed element types top-down. Indent shows nesting. The same content repeats for several `targetWidth` bands (VeryNarrow, Narrow, AtLeast:Standard). I list one wide band and note the narrow change. All outlines are documented (read from the JSON). Design notes are quoted or paraphrased from each README.

#### (a) Notification or update: `expense-report`

- JSON: https://github.com/OfficeDev/Microsoft-Teams-Adaptive-Card-Samples/blob/main/samples/expense-report/card.json
- Mapping to the job is inferred. The card tells the user their expense was approved, so it works as an update.
- Outline:
  - TextBlock, Large, Bolder. Headline sentence: "Your 'Travel to Seattle' expenses have been approved!"
  - ColumnSet: Column auto with a 44px rounded Image, Column stretch with title (Bolder), then a status line of Icon xxSmall `CheckmarkCircle` in Good beside TextBlock "Approved" (Small, Bolder, Good), then a date TextBlock (Small, Bolder) and a note TextBlock (Small, subtle).
  - ColumnSet with a right-aligned row: Icon `Receipt` and a count, Icon `Comment` and a count, amount, and ChevronDown/ChevronUp icons for expand and collapse.
  - Container `style=emphasis` (hidden until expanded) holding rows in a nested `style=default` Container. Each row is a ColumnSet with a label (Small) and a right-aligned amount (Small, Bolder). Rows are split by separators.
  - ColumnSet with a Person-style Image 24px and a RichTextBlock "Approved by" plus a Bolder name.
  - ActionSet with 1 action: `Action.OpenUrl` "View statement".
- Layout: 2 to 4 columns per row, mostly auto plus stretch. Narrow bands stack the amount under the label.
- Design notes: use a square thumbnail, transparent PNG at 2x. Connect the real expense data. Replace the approver image. Source: https://github.com/OfficeDev/Microsoft-Teams-Adaptive-Card-Samples/blob/main/samples/expense-report/README.md

#### (b) Approval or request: `time-off-request`

- JSON: https://github.com/OfficeDev/Microsoft-Teams-Adaptive-Card-Samples/blob/main/samples/time-off-request/card.json
- Outline:
  - TextBlock, Large, Bolder: "Time off request".
  - Hero Image, rounded corners. Two images swap by width: a taller one for narrow bands and a shorter one for Wide.
  - TextBlock "Current balance" (Bolder, Accent).
  - Container `style=accent` holding one ColumnSet of 3 balance tiles. Each tile has a big number (ExtraLarge, Bolder, Accent), an Icon (`HeartPulse`, `LeafOne`, `Beach`) with a Bolder label, and a Small subtle caption. The tiles use stretch columns when Wide, auto columns when Standard, and a centered icon-over-number stack when Narrow or VeryNarrow.
  - Input.ChoiceSet (leave type), Input.Toggle ("All day"), Input.Date, Input.Number (duration), Input.Text (notes).
  - ActionSet with 1 action: `Action.Submit`, `style=positive`, "Submit". Separator above it, spacing ExtraLarge.
- Design notes: build separate hero images for standard, narrow and veryNarrow, and a shorter one for wide. Connect the real balance data. Adjust the inputs. Source: https://github.com/OfficeDev/Microsoft-Teams-Adaptive-Card-Samples/blob/main/samples/time-off-request/README.md
- Its simpler sibling is `simple-time-off-request`, with one ChoiceSet, one Date input and one positive Submit. JSON: https://github.com/OfficeDev/Microsoft-Teams-Adaptive-Card-Samples/blob/main/samples/simple-time-off-request/card.json

#### (c) Status digest or list of items: `list`

- JSON: https://github.com/OfficeDev/Microsoft-Teams-Adaptive-Card-Samples/blob/main/samples/list/card.json
- Outline (AtLeast:Narrow band):
  - TextBlock, Large, Bolder greeting line, then an intro TextBlock.
  - 3 Containers with `style=emphasis`. Each holds one ColumnSet: Column auto with a 56px rounded Image, Column stretch with a Small subtle meta line ("Video · 12min"), a Bolder title, and a source line.
  - Spacing between items is Small. The first uses Medium.
  - ActionSet with 2 actions: `Action.OpenUrl` and `Action.Submit` ("Remind me later").
- VeryNarrow band: it swaps the rows for a pager. Each item is a centered stack with ChevronLeft and ChevronRight icons and 3 `CircleSmall` icons as dots (the active dot uses style Filled).
- Design notes: keep the image small and square so copy has room. Keep descriptions short and set max-line truncation. Add a play glyph over video thumbnails. Source: https://github.com/OfficeDev/Microsoft-Teams-Adaptive-Card-Samples/blob/main/samples/list/README.md

#### (d) Alert or incident: `issue`

- JSON: https://github.com/OfficeDev/Microsoft-Teams-Adaptive-Card-Samples/blob/main/samples/issue/card.json
- Mapping to the job is inferred. It is an issue tracker card. The sample has no alert banner.
- Outline:
  - RichTextBlock, Small: project and key ("Android Scrum Project / SSP-98").
  - ColumnSet: Column auto with Icon `Branch` (Accent), Column stretch with the title (Large, Bolder).
  - Table with 2 columns and 4 rows (Status, Due Date, Priority, Assigned To) for AtLeast:Narrow. The Priority cell holds Icon xSmall `Flag` in Attention plus red text "Critical". The Assigned To cell holds a 16px avatar Image plus a name.
  - VeryNarrow band: a Container that repeats the same 4 fields as label (Bolder) over value.
  - ActionSet with 2 actions: `Action.OpenUrl` "Comment" and `Action.OpenUrl` "Edit Issue". A second ActionSet serves VeryNarrow.
- Design notes: hyperlink the primary path name to the item. The README sizes the avatar at 20x20 and status icons at 16x16 inside a 20x20 frame. Test icons in light and dark. Source: https://github.com/OfficeDev/Microsoft-Teams-Adaptive-Card-Samples/blob/main/samples/issue/README.md
- Close variant for incidents: `work_item` shows a Bug title with a Filled `CircleSmall` icon in Attention beside "Blocked", then the owner. Actions are `Action.OpenUrl` "Open" and `Action.Submit` "Follow". JSON: https://github.com/OfficeDev/Microsoft-Teams-Adaptive-Card-Samples/blob/main/samples/work_item/card.json

#### (e) People or assignment: `insights`

- JSON: https://github.com/OfficeDev/Microsoft-Teams-Adaptive-Card-Samples/blob/main/samples/insights/card.json
- Outline (AtLeast:Standard band):
  - TextBlock, Large, Bolder: "Credit limit details".
  - ColumnSet: Column stretch with the company name (Bolder), Column auto with a Badge (`style=Good`, `size=Large`, `appearance=Tint`, `icon=CheckmarkCircle`, text "Approved").
  - ColumnSet with 3 auto columns. "Current Risk Class" with a Filled Good `CheckmarkCircle` icon. "Requested by" with a 20px Person-style Image and a name. "Approvers" with 3 Person-style avatars in a row. Labels are Small and Bolder.
  - TextBlock "Current Credit Management Data" (Small, Bolder).
  - Label and value pairs (Small subtle label, Small Bolder value) for limit, exposure and utilization.
  - ActionSet with 1 action: `Action.ShowCard` "Show graphical data", which reveals a chart section.
- Narrow bands: the badge moves under the title, and the 3 people groups stack in a Container.
- Design notes: customize the title, company name and badge style. Replace the graph section or the chart code. Source: https://github.com/OfficeDev/Microsoft-Teams-Adaptive-Card-Samples/blob/main/samples/insights/README.md

#### (f) Summary with one key metric: `account`

- JSON: https://github.com/OfficeDev/Microsoft-Teams-Adaptive-Card-Samples/blob/main/samples/account/card.json
- Mapping to the job is inferred. The card shows one headline name and a few facts. The estimated revenue is the nearest thing to a key metric.
- Outline (AtLeast:Standard band):
  - ColumnSet: Column stretch with the company name (Large, Bolder), Column auto "Status" over "In Progress" (Small, Bolder, Good), Column auto "Opportunity Score" over "91 - Grade A", with a separator.
  - 3 or 4 columns (widths 20, 25, 25, stretch) of subtle label over plain value: Account, Est. Revenue, Owner (avatar and name).
  - ColumnSet with a 35px Person-style Image, name, "Contact" caption, and a "See more" and "See less" toggle with ChevronDown and ChevronUp icons in Accent.
  - ActionSet with 1 action: `Action.OpenUrl` "View Details", with a separator and spacing ExtraLarge.
- Narrow band: a Table with 2 columns of label and value. VeryNarrow band: stacked label over value in a Container.
- Design notes in the README only repeat the shared steps. Source: https://github.com/OfficeDev/Microsoft-Teams-Adaptive-Card-Samples/blob/main/samples/account/README.md
- Observation for the skill, inferred: the Microsoft metric cards do not enlarge the number. `time-off-request` is the one sample that does, with `size=ExtraLarge`, `weight=Bolder` and `color=Accent` for each balance.

### 1.4 Patterns across all eight outlined samples (inferred)

- Titles use `Large` and `Bolder`. Labels use `Small` and `isSubtle`. Values use default or `Bolder`. Source: the JSON files above.
- Status uses an Icon and colored text together, never color alone. Examples: Good `CheckmarkCircle` with "Approved", Attention `Flag` with "Critical", Attention `CircleSmall` with "Blocked".
- A card has 1 or 2 actions. The Teams design page says 1 to 3 is best. See section 2.
- A `Container` with `style=emphasis` or `accent` marks a sub-region.
- Responsive behavior is built from `targetWidth` variants of the same content.

## 2. Card types on the legacy Teams design page

Source for all lines: https://learn.microsoft.com/en-us/microsoftteams/platform/task-modules-and-cards/cards/design-effective-cards (the page marks itself legacy). Documented.

- Hero: "Our largest card. Use for sharing articles or scenarios where an image tells most of the story."
- Thumbnail: "Use for sending a simple actionable message."
- List: "Use in scenarios where you want the user to pick an item from a list, but the items don't need a lot of explanations."
- Digest: "Use for news digests and round-up posts." The page adds that a Thumbnail card is better for a single update or news item.
- Media: "Use when you want to combine text and media, like audio or video."
- People: "Use when you want to efficiently communicate the individuals involved in a task."
- Request ticket: "Use to get quick inputs from a user to automatically create a task or ticket."
- ImageSet: "Use to send multiple image thumbnails."
- ActionSet: "Use when you want to the user to select a button, then gather addition user input from the same card." (The typos are in the source.)
- ChoiceSet: "Use to gather multiple inputs from the user."

Other claims on the same page, documented:

- Anatomy: include a header (clear and concise), body copy (details too long or not important enough for the header), and primary actions. Best practice is 1 to 3 primary actions. The limit is 6.
- Cards designed for a narrow screen scale well on wide screens. The reverse is not true.
- Column widths: use `auto` for varied content. Do not set `auto` on every column, because a button can be cut off. Use `stretch` on one column when the others are fixed. Use `<number>px` for numbers and percentages. Teams mobile has no horizontal scroll.
- Set `"wrap": true` on each TextBlock because text does not wrap by default.

## 3. Nielsen Norman Group

### 3.1 The 10 usability heuristics

Source: https://www.nngroup.com/articles/ten-usability-heuristics/ (Jakob Nielsen, 1994, last reviewed 2024-01-30). Documented. One line each, paraphrased from the page.

1. Visibility of system status: always tell users what is happening, with timely feedback.
2. Match between the system and the real world: use the users' words and real-world conventions, not internal jargon.
3. User control and freedom: give a clearly marked way out of a mistaken action, such as Undo or Cancel.
4. Consistency and standards: the same word or action means the same thing. Follow platform and industry conventions.
5. Error prevention: remove error-prone conditions, or ask for confirmation before the user commits.
6. Recognition rather than recall: show options and information. Do not make people remember them.
7. Flexibility and efficiency of use: offer shortcuts and personalization for experts, hidden from novices.
8. Aesthetic and minimalist design: leave out irrelevant or rarely needed information, because it competes with the relevant.
9. Help users recognize, diagnose and recover from errors: use plain language, name the problem, suggest a fix.
10. Help and documentation: best if not needed, otherwise searchable, in context, task-focused and concrete.

### 3.2 Cards as a UI pattern

Source: https://www.nngroup.com/articles/cards-component/ (Page Laubheimer, 2016-11-06). Documented.

- A card is "a container for a few short, related pieces of information", a linked, short representation of one conceptual unit.
- Cards have 4 properties: they group related information, they summarize and link to detail, they resemble physical cards (border, contrasting background), and they allow flexible layouts.
- Cards suit browsing and heterogeneous items. They suit dashboards. They are weaker than lists for search, scanning and comparing, because layout is less predictable and they take more space.
- Very homogeneous items belong in a list or grid, not in cards.
- Teams use, inferred: a Teams card is one conceptual unit with a summary and an entry point to detail. Bots that post many near-identical items should consider one digest card with rows, not many cards.

### 3.3 Visual hierarchy

Source: https://www.nngroup.com/articles/visual-hierarchy-ux-definition/ (Kelley Gordon, 2021-01-17). Documented.

- Visual hierarchy guides the eye through elements in order of intended importance. Three levers: color and contrast, scale, grouping.
- Color and contrast: reserve bright and warm colors for important items. Reserve red for warnings or errors. Use no more than 3 contrast variations. Do not rely on color alone.
- Scale: use no more than 3 sizes. Make the most important element biggest. Limit big elements to 2.
- Grouping: use whitespace first. Add a container only if spacing is not enough, and use containers sparingly.
- Squint test: blur the design to see what stands out. Test with real content, because strong content can break the intended hierarchy.

### 3.4 Gestalt: proximity, similarity, common region

- Proximity. https://www.nngroup.com/articles/gestalt-proximity/ (Aurora Harley, 2020-08-02). Documented.
  - Items close together read as a group. Proximity can override color or shape similarity.
  - Keep related items near each other. Items far away look unrelated and get overlooked, as in a Skip link far from the main action.
  - Responsive layouts can break proximity when columns stack. Check each width. (This applies to `ColumnSet` stacking in Teams, inferred.)
- Similarity. https://www.nngroup.com/articles/gestalt-similarity/ (Aurora Harley, 2020-09-06). Documented.
  - Items that share color, shape or size read as related, even when far apart.
  - Same-color buttons read as equal in importance. Reserve one color for the primary action.
  - Similar shapes or icons for different things signal a false relationship. Do not reuse one icon for different categories.
- Common region. https://www.nngroup.com/articles/common-region/ (Aurora Harley, 2020-07-12). Documented.
  - Items inside one boundary (border or background) read as a group. This can override proximity and similarity.
  - Use it when spacing cannot separate groups. Overuse creates clutter.
  - The cards article ties this to why cards work: https://www.nngroup.com/articles/cards-component/
  - Teams use, inferred: `Container` with `style=emphasis` is the common-region tool. Use it for one sub-group, not for every row.

## 4. Adaptive Card icon catalog

### 4.1 How I found the names

- The hub page `https://adaptivecards.microsoft.com/content/icon.md` exists and is documented below. The catalog topic raw file `content/icon-catalog.md` returns 404, and so do `IconCatalog`, `Icon-catalog` and `icon-catalog.json`.
- The hub is the Adaptive Card Designer app. Its script `https://adaptivecards.microsoft.com/main.bundle.js` (about 19 MB, first-party) ships the icon data. I extracted every icon key from it (2,516 names). Documented as first-party code. It is inferred that this list equals the published catalog page, which I could not read.
- `icon.md` says all catalog icons come in regular and filled styles, are monochrome, and take the standard font colors. Documented. https://adaptivecards.microsoft.com/content/icon.md
- `icon.md` says to use Icon in place of custom image icons when you can, because the SVGs stay sharp and follow the host theme. It also says to use icons sparingly and to scale them to context. Documented. Same URL.
- In an action `iconUrl`, use `icon:<Name>` for regular or `icon:<Name>,filled` for filled. Documented. https://adaptivecards.microsoft.com/content/icons.md

### 4.2 Names by meaning

Name values are case-sensitive PascalCase. Documented as keys in the bundle. https://adaptivecards.microsoft.com/main.bundle.js

| Meaning | Exact `name` values present | Note |
|---|---|---|
| question | `Question`, `QuestionCircle` | both present |
| information | `Info` | `InfoShield` also exists. `InfoCircle` is absent |
| warning | `Warning` | `WarningShield`, `Important` also exist |
| error or blocked | `ErrorCircle`, `DismissCircle`, `Prohibited` | `Blocked` is absent. `PresenceBlocked` exists |
| success or checkmark | `CheckmarkCircle`, `Checkmark` | `CheckmarkCircle` is used in the Microsoft samples |
| calendar | `Calendar` | many variants such as `CalendarClock` |
| clock or due | `Clock` | `ClockAlarm`, `Timer`, `FlagClock` also exist |
| person | `Person` | |
| people | `People` | |
| document | `Document` | |
| folder | `Folder` | `FolderOpen` also exists |
| link or open | `Link`, `Open` | `LinkSquare` also exists |
| chevron right | `ChevronRight` | `ChevronLeft`, `ChevronUp`, `ChevronDown` also exist |
| alert or bell | `Alert` | `AlertOn`, `AlertUrgent`, `AlertBadge` exist. `Bell` is absent. `ServiceBell` exists but is a different object |
| flag | `Flag` | |
| comment | `Comment` | |

Other names used by Microsoft samples, documented (read from the sample JSON): `Receipt`, `Branch`, `Megaphone`, `CircleSmall`, `HeartPulse`, `LeafOne`, `Beach`, `ThumbLike`. Source: https://github.com/OfficeDev/Microsoft-Teams-Adaptive-Card-Samples/tree/main/samples

### 4.3 Is "QuestionCircle" valid?

- Yes. `QuestionCircle` is a key in the icon data in the hub bundle. Documented (first-party code). https://adaptivecards.microsoft.com/main.bundle.js
- The published catalog page was not readable. So the match with the catalog page is inferred.
- The samples always use PascalCase. The Teams page example uses lowercase `calendar`. I did not test whether lowercase renders. Use PascalCase. Inferred. https://learn.microsoft.com/en-us/microsoftteams/platform/task-modules-and-cards/cards/cards-format

### 4.4 Icon element properties

- `size` values: `xxSmall`, `xSmall`, `Small`, `Standard`, `Medium`, `Large`, `xLarge`, `xxLarge`. That is 8 sizes. Documented. https://adaptivecards.microsoft.com/content/icon.md
- The Teams page lists the allowed sizes without `Standard` but gives the default as `Standard`. That is a source inconsistency. Documented. https://learn.microsoft.com/en-us/microsoftteams/platform/task-modules-and-cards/cards/cards-format
- `color` values: `Default`, `Dark`, `Light`, `Accent`, `Good`, `Warning`, `Attention`. Default is `Default`. Documented (the Teams page lists all but `Default` as allowed values, and the hub `TextColor` enum in the bundle lists all 7). https://learn.microsoft.com/en-us/microsoftteams/platform/task-modules-and-cards/cards/cards-format and https://adaptivecards.microsoft.com/main.bundle.js
- `style` values: `Regular`, `Filled`. Documented. Same Teams page.
- `selectAction` is supported on Icon. All action types except `Action.ShowCard`. Documented. Same Teams page.
- Version: Icon is defined at schema version 1.5 in the SDK. Documented (SDK property definitions use `v1_5`). https://adaptivecards.microsoft.com/main.bundle.js

## 5. Badge element

### 5.1 Properties

All documented (read from the `Badge` class in the first-party SDK bundle). https://adaptivecards.microsoft.com/main.bundle.js

| Property | Values | Default |
|---|---|---|
| `text` | string | none |
| `icon` | an icon catalog name | none |
| `iconPosition` | `Before`, `After` | `Before` |
| `style` | `Default`, `Subtle`, `Informative`, `Accent`, `Good`, `Attention`, `Warning` | `Default` |
| `appearance` | `Filled`, `Tint` | `Filled` |
| `size` | `Medium`, `Large`, `ExtraLarge` | `Medium` |
| `shape` | `Square`, `Rounded`, `Circular` | `Circular` |
| `tooltip` | string | none |

- Rendering detail, documented (same bundle): text is bold (weight 600), single line, truncated with an ellipsis. `Rounded` has a 4px radius.
- The Microsoft sample uses `style=Good`, `appearance=Tint`, `size=Large`, `icon=CheckmarkCircle` for "Approved". Documented. https://github.com/OfficeDev/Microsoft-Teams-Adaptive-Card-Samples/blob/main/samples/insights/card.json
- The same sample puts the badge in a right-aligned auto Column beside a stretch title. Narrow bands move it under the title. Documented. Same URL.
- The same sample also shows the icon-plus-colored-text pattern in place of a badge (`expense-report`). Use it if a badge is not supported. Inferred. https://github.com/OfficeDev/Microsoft-Teams-Adaptive-Card-Samples/blob/main/samples/expense-report/card.json

### 5.2 Version

- Badge properties are defined at schema version 1.5 in the SDK. Documented. https://adaptivecards.microsoft.com/main.bundle.js
- The Adaptive Cards 1.6 JSON schema has no `Badge` or `Icon` definition. I searched the `definitions` of the 1.6.0 file (73 entries) and the published `adaptive-card.json` (68 entries). Both are missing them. So Badge and Icon are hub-era elements outside the classic schema files. Documented (absence found by search of `definitions` for the strings Badge and Icon). https://raw.githubusercontent.com/microsoft/AdaptiveCards/main/schemas/1.6.0/adaptive-card.json and https://adaptivecards.io/schemas/adaptive-card.json

### 5.3 Teams support

- The Teams "Format cards in Teams" page documents the `Icon` element (properties above). It does not document a `Badge` element. The only match for "badge" is the `badge` property of `CompoundButton`. Documented (absence). https://learn.microsoft.com/en-us/microsoftteams/platform/task-modules-and-cards/cards/cards-format
- The element lists on that page (the allowed `items` for `Layout.AreaGrid` and similar) include `Icon`, `Rating`, `CompoundButton` and charts. They do not include `Badge`. Documented (absence). Same URL.
- A Microsoft starter card for Teams uses `Badge` (`insights`). So Microsoft ships it as a Teams sample. Whether Teams desktop and Teams mobile both render it is unconfirmed. Inferred. https://github.com/OfficeDev/Microsoft-Teams-Adaptive-Card-Samples/blob/main/samples/insights/card.json
- Teams desktop versus mobile support for Badge: no primary source found. See Gaps.

## 6. Fluent 2 guidance

All lines below are documented. I read the rendered text of each page. The pages also show do and don't images that I could not read as text.

### 6.1 Badge

Source: https://fluent2.microsoft.design/components/web/react/core/badge/usage

- Definition: a badge is a visual indicator of the status or description of an associated component. It uses short text, color and icons for quick recognition.
- Place a badge on or near the component it describes, close enough to make an obvious connection.
- Use badge color on purpose, to draw focus to the areas of highest importance.
- If a badge uses a warning or danger color, give people a way to resolve the problem where possible.
- Use semantic color to show what to do next.
- Do not mix badge sizes in the same context.
- Keep text to one or two words that describe a state. Do not include too much. Avoid labels that truncate.
- Use sentence-style capitalization.
- Badges have no built-in max width. Add your own truncation.
- Badges are not focusable by default. If a badge has a tooltip, make it focusable.
- An icon-only badge needs an aria label (a text equivalent). Inferred for cards: give a text label next to the icon so the status is not icon-only.

### 6.2 Avatar

Source: https://fluent2.microsoft.design/components/web/react/core/avatar/usage

- An avatar shows an image or text that represents a person or group. It can also show status and activity.
- Standard avatars are circles for one person. Group avatars are squares for teams, organizations or companies.
- Presence badges are hard to perceive on avatars of 32px and smaller. Add a text version of the status, such as a tooltip.
- For many people, use avatar group instead of a long row of avatars.
- Teams use, inferred: Microsoft sample cards use 16 to 35px person images. Add the name as text beside any avatar that carries meaning.

### 6.3 Persona

Source: https://fluent2.microsoft.design/components/web/react/core/persona/usage

- A persona is a person with context: an avatar, a presence badge, and up to four lines of text.
- Keep each text slot to one word or a short phrase. For more detail, add an interaction such as a popover.
- In tight layouts, drop the avatar and show presence beside the name (`presenceOnly`).
- Use sentence-style capitalization and no periods in text slots.
- Text slots wrap when the container shrinks.

### 6.4 Card

Source: https://fluent2.microsoft.design/components/web/react/core/card/usage

- A card is a container for information and actions about one concept or object, such as a document or a contact.
- Use cards consistently for particular use cases across experiences.
- Plan the anatomy: header (names and titles), preview (images), body, footer (actions). All slots are optional.
- Think about the information hierarchy and split it into sections.
- Cards align vertically or horizontally.
- With several actions, put buttons and links in the card. With one obvious action, the whole card can act as a button.
- Hover and focus states hint at a selectable card. For a stronger cue, add a floating action.
- Give selectable cards meaningful aria labels.
- Content must be bite-sized and show the first thing people need to know. Keep it brief and action-oriented.
- Teams use, inferred: Adaptive Cards in Teams cannot set card hover or focus modes. The card-level lines about hierarchy, brevity and one clear action still apply.

## Gaps

- The hub topic files for `Badge`, `icon-catalog` and other element topics return 404 at `content/<topic>.md`. Only `icon.md` and `icons.md` were readable. The topic list lives elsewhere. I could not read the Badge page's text or its support table.
- The icon catalog names come from the icon data in the Designer bundle. I did not read the published catalog page. I did not render `QuestionCircle` in a card.
- Teams desktop and Teams mobile support for `Badge` is unconfirmed. No Teams doc names it. The only evidence is one Microsoft Teams sample that uses it. A render test in each client is needed.
- The Teams page says Icon default size is `Standard` but omits `Standard` from its allowed values. I did not test which is true in Teams.
- The Teams page lists Icon `color` without `Default` in the allowed values and also gives `Default` as the default. The hub enum includes it. Test before relying on it.
- Starter sample READMEs share one template. Only 4 of 17 carry sample-specific advice (image sizes, truncation, hyperlinks, hero variants). There is no README guidance on notification, alert or metric card design.
- The starter collection has no alert or incident card, no digest card and no key-metric card. My mappings for (a), (d) and (f) are the nearest fit and are inferred.
- I outlined 8 of 17 sample JSON files. I did not parse the other 9 beyond their README text.
- NN/g does not publish a page on cards inside chat. The three Gestalt pages give no numeric spacing values. Teams spacing values come from other sources.
- Fluent 2 do and don't examples are images. I could not read them. The lines above come from page text only. Fluent 2 pages target web React, not Adaptive Card elements, so every use for cards is a transfer by analogy.
- I did not check Fluent 2 pages for Badge on Teams mobile, or any dark mode and high contrast behavior of Badge.
