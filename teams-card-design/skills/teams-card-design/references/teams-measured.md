# Teams card behavior, measured

What Teams and the Adaptive Cards Designer did with real cards. Written 2026-12-16 from seven
cards posted to a notes chat through a Power Automate flow that takes the card as a string
and posts it with "Post card in a chat or channel". Each entry says how somebody saw it. Update an entry when a new
measurement disagrees. Do not delete the old reading. Mark it superseded and date the new one.

## Posting

- **The Microsoft 365 connector cannot post a card.** `teams_send_chat_message` takes only
  text or HTML, and its sanitizer removes an `<attachment>` tag. Measured by a read-back of
  the posted message on 2026-12-16. Its `attachments` list was empty.
- **The `az login` Graph token cannot post either.** Its scopes hold no chat permission.
  Measured by decoding the token's `scp` claim on 2026-12-16.
- **The flow posts a real card.** It takes `cardJson` (a string), `chatId` and `postAs`
  (`User` or `Flow bot`). Graph returns the message with an attachment of type
  `application/vnd.microsoft.card.adaptive`. Measured on 2026-12-16.
- **An HTTP 202 from the flow does not prove the card posted.** The flow accepts the request
  before the Teams step runs. Read the run history, or read the message back.
- **`postAs: Flow bot` cannot post to the notes chat (`48:notes`).** Reported by the agent
  that built the flow. Nobody has tested `Flow bot` anywhere yet.
- **The Teams message search lags.** Twice, a search right after a post found nothing. The
  flow run history answered at once.

## Rendering in Teams desktop, dark theme

- **A Column ignores a pixel width that is smaller than its content and padding.** A column
  set to `4px` with a data-URI background drew as a block about 45 px wide. Seen in a
  screenshot of card v3. Do not draw a thin rule with a column.
- **`msteams.width: Full` had no visible effect on a card posted as the user.** The card
  stayed inside the message bubble. Seen in screenshots of cards v2 to v4. Inferred cause:
  the setting applies to bot posts. Not tested with `Flow bot`.
- **The `accent` container style draws as near-black navy in dark theme.** It added little
  color. Seen in a screenshot of card v2.
- **`emphasis`, `good` and `warning` container styles draw as distinct tinted blocks.** Seen
  in card v2.
- **`roundedCorners` on a Container gave only a small radius.** Seen in card v2.
- **A Container or card `backgroundImage` with a 1x1 PNG data URI and `fillMode: Repeat`
  paints a solid color.** Seen in cards v4 and v5. The color stays fixed in both themes.
- **An emoji in a TextBlock renders as a color glyph.** Seen in card v2.
- **`iconUrl: "icon:Open"` on `Action.OpenUrl` shows a Fluent icon on the button.** Seen in
  cards v3 to v5.
- **A lighter strip runs along the top edge of every card.** It belongs to the Teams card
  frame. Seen on cards v2 to v5. Nothing in the card removes it, as far as anybody has tried.
- **A data-URI `Image` with `size: Stretch` fills the card width.** Teams drew a 1600 px
  image at about 385 points wide, near one quarter scale. Text inside it shrinks to match.
  Seen in card v4. Size text in an image for the display width, not for the file width.

- **Card v7 matched its Designer preview in Teams desktop dark.** Seen in a screenshot on
  2026-12-16. The bleeding brand band, a mid-tone blue, drew full width and about 20 px tall. The
  `accent` container drew navy. FactSet markdown links rendered. Text followed the theme.
- **A navy logo chip next to a navy `accent` block reads as two competing blocks.** Seen in
  card v7. In dark theme `accent` is close to navy, so keep a navy brand color out of the
  body when the card has an `accent` block.

- **Card v8 matched its Designer preview in Teams desktop dark.** Seen in a screenshot on
  2026-12-16. The mid-tone blue header band drew full width at about 45 px tall with a
  navy logo at the left. That navy logo on that blue computes to about 3.5:1, which is readable,
  and logos are exempt from WCAG contrast. Light theme is still unchecked.

## Size

- **Card v5 was 21.4 KB and posted.** Nobody has measured the failure point. Microsoft Q&A
  gives about 28 KB, and that is an answer from a forum, not a reference page.
- **A quantized PNG keeps an image small.** A 1200 x 520 headline and timeline image with
  24 colors was 14 KB. Base64 adds about one third.

## The Designer preview, compared with Teams

- **The Designer's Preview shows four widths at once:** very narrow, narrow, standard and
  wide. Teams screenshots from the desktop show only one.
- **The Designer has no Teams host option.** It renders a generic dark theme. The standard
  width looked close to Teams desktop for cards v5 and v6. It does not show the Teams frame
  strip. Treat the Designer as a fast first check and Teams as the final one.
- **`targetWidth` works in the Designer.** Card v6 swapped an image headline for a text
  headline at `VeryNarrow`. Teams desktop has not shown this yet, and Teams mobile has not
  been tested.
- **An Image with `size: Stretch` and `height: "3px"` collapses to a dot.** The pixel
  height wins and the width shrinks to match the 1x1 source. Seen in the Designer for card
  v7. Draw a full-width color band as a Container with `bleed: true`, a solid
  `backgroundImage` and `minHeight` instead. It draws about 16 px tall, because the
  container keeps its padding. Seen in the Designer for card v7.
- **Superseded 2026-12-16: "`QuestionCircle` did not render in the Designer" (card v7).**
  The name is valid. The Designer loads Icon glyphs asynchronously, and the v7 screenshot
  came about one second after the preview opened, before the glyph arrived. A test card on
  2026-12-16 showed `QuestionCircle`, `CheckmarkCircle`, `Warning`, `ErrorCircle`, `Info`,
  `Clock`, `Person` and `Open` all blank right after upload, and all drawn three seconds
  later, in a plain card and inside an `accent` block. Wait before you judge an icon.
- **Badge renders in the Designer with its icon**, in `Warning`, `Attention` and `Good`
  styles with `appearance: Tint`. Seen on 2026-12-16. Teams support is not yet seen.
- **`iconUrl: "icon:Open"` renders on a button in Teams desktop.** Seen in cards v3 to v8.
- **The `Icon` element renders in Teams desktop dark.** `Warning`, `ErrorCircle` and
  `CheckmarkCircle` drew in default ink in the status digest, and `ErrorCircle` drew in the
  alert. Seen in a screenshot of the pattern samples on 2026-12-16.
- **Pattern samples in Teams desktop dark matched the Designer.** The `emphasis` list
  surface drew near-black, darker than the card. The `attention` block drew deep red with
  light text, and a title-weight headline inside it read clearly. The metric value at
  ExtraLarge led its card. Seen on 2026-12-16 for approval, status digest, alert and
  metric summary. Teams light theme is still not seen for any card.
- **The update and decision request samples also matched in Teams desktop dark.** The
  `QuestionCircle` icon in `Accent` color drew inside the navy `accent` ask block. Seen on
  2026-12-16. So all six patterns are now seen in Teams dark.
- **Teams desktop light theme, all six patterns, seen 2026-12-16.** The brand band, the
  type, FactSets and buttons read well. The `accent` ask block draws a lavender so pale it
  nearly matches the white card, and the `attention` alert block draws faint pink. In dark
  theme both were the strongest elements. In light theme the eye skips them, so a
  highlight cannot rely on its fill. The `emphasis` list surface draws a very pale gray,
  which suits a quiet group. Icons draw in dark ink and read clearly.
- **The frame fixes the light-theme highlight, seen in Teams on 2026-12-16.** The decision
  request and alert were posted again with `showBorder`, `roundedCorners` and a filled
  icon. In Teams light theme the ask block drew a clear lavender border with a filled
  purple question icon, and the alert drew a red border with a filled dark error icon.
  The unframed alert from earlier sat in the same chat for comparison. The framed block
  reads as the card's key element, and the unframed one does not.
- **In the Designer's light theme, `accent` draws as pale lavender.** The ask block still
  reads as a separate group, but its emphasis is far weaker than the navy it shows in dark
  theme. Seen for the decision request pattern on 2026-12-16. Not yet seen in Teams light.
- **A mid-tone blue band with a navy logo reads the same in light and dark.** Seen in the
  Designer for the pattern samples on 2026-12-16.
- **An action label truncates at very narrow width.** "Review and approve" and "Open the
  migration story", each with an icon, cut off with an ellipsis. Seen in the Designer on
  2026-12-16. The linter now caps a label at 14 characters with an icon and 18 without.
  Those limits are estimates from two cases, not a measured boundary.
- **A FactSet stacks label over value at very narrow width.** It stays readable, but four or
  more pairs make a long column. Seen for the approval pattern.
- **One image cannot serve every width.** In card v6 the 800 px timeline image made 6 pt
  labels at very narrow width and oversized labels at standard width.

- **A status digest with six list rows and markdown links in each row name posted and read
  well.** A data quality run card (9.8 KB, status digest pattern, `danger`, `caution` and
  `good` row icons) posted to the notes chat on 2026-12-17, and the person who asked for
  it reviewed it in Teams as "looks good". No screenshot, so the theme and the exact render
  are not recorded.

## Status markers, 2026-12-17

- **`Circle` renders as a filled dot with `style: Filled`, `size: xSmall`, and the `Good`,
  `Warning` and `Attention` colors.** Seen in the Designer in both themes. In Designer
  light theme `Warning` draws olive brown, not the yellow #f8d22a of the Teams host file.
  In Designer dark theme `Attention` draws pale pink and `Warning` pale yellow. Teams has
  not been seen yet. An incident card posted to the notes chat on 2026-12-17 for that
  check.
- **A three-key legend breaks its words at very narrow width** ("War n", "Err or",
  "Resolv ed"). Seen in the Designer. `legend()` now hides itself below Narrow with
  `targetWidth: atLeast:Narrow`, and each row starts its detail line with the state word.
