# Industry standards for Adaptive Cards in Teams chats
Reference layer of the teams-card-design skill. Researched 2026-12-16. Each claim has a source URL and a mark: documented (a primary source says it) or inferred (derived by us, or not stated in the source).

Raw content of the Adaptive Cards hub pages is at `https://adaptivecards.microsoft.com/content/<topic>.md`. The hub itself is a script-rendered page. The `.md` URLs are what the hub loads. Source for that path: inspected the hub bundle at https://adaptivecards.microsoft.com/main.bundle.js (inferred as a stable URL).

## 1. Fluent 2, the design system under Teams

### 1.1 Type ramp (web)
Font family is Segoe UI. Mark: documented. Source: https://fluent2.microsoft.design/typography

| Style name | Weight name | Size / line height (px) |
|---|---|---|
| Caption 2 | Regular (Strong: Semibold) | 10 / 14 |
| Caption 1 | Regular (Strong: Semibold, Stronger: Bold) | 12 / 16 |
| Body 1 | Regular (Strong: Semibold, Stronger: Bold) | 14 / 20 |
| Subtitle 2 | Semibold (Stronger: Bold) | 16 / 22 |
| Subtitle 1 | Semibold | 20 / 26 |
| Title 3 | Semibold | 24 / 32 |
| Title 2 | Semibold | 28 / 36 |
| Title 1 | Semibold | 32 / 40 |
| Large Title | Semibold | 40 / 52 |
| Display | Semibold | 68 / 92 |

- The table above is documented. Source: https://fluent2.microsoft.design/typography
- The page lists style names. It does not list code token names or numeric weights. Mark: documented.
- Numeric weights 400 (Regular), 600 (Semibold), 700 (Bold) are the usual mapping. Mark: inferred. The Teams host config uses 400 and 600 (see section 2).
- Line height is about 1.33 to 1.43 times size for body and caption styles. Mark: inferred, computed from the table (14/20 = 1.43, 12/16 = 1.33).
- Card use: Body 1 is the base text. Use Semibold for emphasis, not a larger size. Mark: inferred. It follows from the card host sizes in section 2.

### 1.2 Spacing ramp
- Base unit is 4 px. Mark: documented. Source: https://fluent2.microsoft.design/layout
- Tokens (px): none 0, size20 2, size40 4, size60 6, size80 8, size100 10, size120 12, size160 16, size200 20, size240 24, size280 28, size320 32, size360 36, size400 40, size480 48, size520 52, size560 56. Mark: documented. Source: https://fluent2.microsoft.design/layout
- The values 2, 6 and 10 exist to align icons to the 4 px grid. Mark: documented. Same source.
- Close elements read as related. Use space, not dividers, to group content. More space around an element draws more attention. Mark: documented. Same source.
- Minimum touch target is 44 by 44 on web and iOS. Mark: documented. Same source.
- The card host spacing values 8, 12, 16, 20, 24 all sit on this ramp (section 2). Mark: inferred.

### 1.3 Corner radius and stroke
- Radius tokens: None 0, Small 2, Medium 4, Large 8, X-Large 12, Circle 50%. Mark: documented. Source: https://fluent2.microsoft.design/shapes
- Rectangles default to 4 px. Shapes under 32 px use 2 px. Large and extra-large components use 8 and 12 px. Mark: documented. Same source.
- Do not round corners on parts that touch the screen edge. Mark: documented. Same source.
- Stroke tokens on web: Thin 1, Thick 2, Thicker 3, Thickest 4 px. Mark: documented. Same source.
- Scale stroke with element size so visual weight stays even. Use rounded caps. Mark: documented. Same source.
- In an image, draw card-like panels with a 4 px radius and a 1 px stroke. Draw larger panels at 8 px. Mark: inferred, applying the tokens above.
- Elevation: cards use the low shadow ramp ($shadow2 to $shadow16). Use no main-ramp shadow on colored surfaces. Mark: documented. Source: https://fluent2.microsoft.design/elevation. An Adaptive Card cannot set shadows. Use this only inside a drawn image. Mark: inferred.

### 1.4 Color roles
- Neutral colors are blacks, whites and grays. They carry surfaces, text and layout. Mark: documented. Source: https://fluent2.microsoft.design/color
- Brand colors identify the product, such as Teams. Use them for buttons, calls to action and selected states. Overuse on large surfaces weakens hierarchy. Mark: documented. Same source.
- Status colors: red for danger, yellow for caution, green for positive feedback. Use them only for important information, never for decoration. Mark: documented. Same source.
- Never use color as the only signal. Pair it with text or a graphic. Mark: documented. Same source.
- Mapping to Adaptive Card names: default and emphasis styles are neutral. Accent is brand. Good, warning and attention are status. Mark: inferred. Source for the names: https://github.com/microsoft/AdaptiveCards/blob/main/samples/HostConfig/microsoft-teams-light.json

### 1.5 Contrast and hierarchy (Fluent accessibility page)
- Text needs 4.5:1. Large text needs 3:1. Large means above 18.5 px bold or 24 px regular. Icons and non-text components need 3:1. Mark: documented. Source: https://fluent2.microsoft.design/accessibility
- Use type size, color, dividers and spacing to group content and signal importance. Keep heading levels consistent. Mark: documented. Same source.
- Layouts must reflow at 320 px and survive 200 percent text zoom. Mark: documented. Same source.

### 1.5a Hierarchy and layout
- Alignment: center objects, left-align text. Mark: documented. Source: https://fluent2.microsoft.design/layout
- Avoid dense content. It overwhelms people. Mark: documented. Same source.

### 1.6 Iconography
- Regular icons are for wayfinding. Filled icons mark selected state or small moments that need more weight. Mark: documented. Source: https://fluent2.microsoft.design/iconography
- 12 px icons give information only. They are too small for interaction. Mark: documented. Same source.
- If you color an icon, use one solid color and check contrast. Mark: documented. Same source.
- Name icons for the object, not the function. Example: Shield, not security. Mark: documented. Same source.
- Check icon meaning across cultures. Mark: documented. Same source.

### 1.7 Content and voice
All marks below: documented. Source: https://fluent2.microsoft.design/content-design
- Use plain language, short sentences and fragments.
- Be concise. Make next steps obvious.
- Use present tense and active voice.
- Use sentence case on Windows, Android and web.
- Address the reader as "you."
- Skip periods in headers, buttons, labels and bullet lists. Use no exclamation points except for celebration.
- Use descriptive link text. Avoid "click here" and words like "above" or "left."
- Write alt text for non-text elements.
- Match tone to context. Direct for headers, friendlier for dashboards.

## 2. Teams host config

### 2.1 Where it is, and its age
- Files: `samples/HostConfig/microsoft-teams-light.json` and `microsoft-teams-dark.json` in the microsoft/AdaptiveCards repo. Mark: documented. Source: https://github.com/microsoft/AdaptiveCards/tree/main/samples/HostConfig
- Last commit touching the light file was 2021-05-12. Mark: documented. Source: GitHub commits API, https://api.github.com/repos/microsoft/AdaptiveCards/commits?path=samples/HostConfig/microsoft-teams-light.json
- The file predates Icon, Badge, targetWidth and schema 1.6. It has no `lineHeights` and no `hostWidthBreakpoints`. Mark: inferred, from reading the JSON keys. The current Teams client may differ. Treat all values below as a 2021 snapshot.
- Config keys present: choiceSetInputValueSeparator, supportsInteractivity, spacing, separator, imageSizes, fontTypes, textStyles, textBlock, containerStyles, actions, adaptiveCard, imageSet, factSet. Mark: documented. Source: https://raw.githubusercontent.com/microsoft/AdaptiveCards/main/samples/HostConfig/microsoft-teams-light.json

### 2.2 Text sizes (px), same in light and dark
Source for 2.2 to 2.5: https://raw.githubusercontent.com/microsoft/AdaptiveCards/main/samples/HostConfig/microsoft-teams-light.json and the `-dark.json` twin. Mark: documented (2021 snapshot).

| Size | px |
|---|---|
| Small | 12 |
| Default | 14 |
| Medium | 14 |
| Large | 18 |
| ExtraLarge | 24 |

- Medium equals Default at 14 px. Do not use Medium to get a size step. Mark: documented, consequence inferred.
- Font family is `'Segoe UI', Tahoma, Geneva, Verdana, sans-serif`. Monospace is `'Courier New', Courier, monospace`. Mark: documented.
- Weights: Lighter 200, Default 400, Bolder 600. Mark: documented.

### 2.3 Spacing (px)
- Small 8, Default 12, Medium 16, Large 20, ExtraLarge 24, Padding 16. Mark: documented. Same source.
- The file has no `extraSmall`. The renderer default is 4. Mark: documented. Source: the library default in https://adaptivecards.microsoft.com/main.bundle.js (`spacing={extraSmall:4,...}`).
- Separator: 1 px line, color `#EEEEEE` in both themes. Mark: documented.
- Image sizes: Small 32, Medium 52, Large 100 px. Mark: documented.

### 2.4 Container styles, background and border
Light theme. Mark: documented.

| Style | Background | Border |
|---|---|---|
| default | #ffffff | #CCCCCC |
| emphasis | #fff9f8f7 (ARGB, so #f9f8f7) | #666666 |
| accent | #C7DEF9 | #62A8F7 |
| good | #CCFFCC | #69E569 |
| attention | #FFC5B2 | #FF764C |
| warning | #FFE2B2 | #FFBC51 |

Dark theme. Mark: documented.

| Style | Background | Border |
|---|---|---|
| default | #ff2d2c2c (ARGB, so #2d2c2c) | #CCCCCC |
| emphasis | #ff292828 (so #292828) | #666666 |
| accent, good, attention, warning | Same pastel values as light | Same as light |

- In dark, the status styles keep their light pastel backgrounds. Text on them uses the "dark" foreground set. Mark: documented, from the JSON.
- Colors with 8 hex digits are ARGB. Alpha comes first. Mark: inferred (convention of the config format, and the values `#ff2d2c2c` and `#bf252424` fit it).

### 2.5 Text colors
Light theme, on default and emphasis styles (normal / isSubtle). Mark: documented.

| Color | Normal | Subtle |
|---|---|---|
| Default | #252424 | #252424 at alpha 0xBF (75 percent) |
| Dark | #252424 | #252424 at 75 percent |
| Light | #ffffff | #f3f2f1 |
| Accent | #6264a7 | #8b8cc7 |
| Good | #92c353 | #92c353 at alpha 0xE5 (90 percent) |
| Warning | #f8d22a | #f8d22a at 90 percent |
| Attention | #c4314b | #c4314b at 90 percent |

Dark theme, on default and emphasis styles. Mark: documented.

| Color | Normal | Subtle |
|---|---|---|
| Default | #ffffff | #ffffff at 75 percent |
| Dark | #201f1f | #2d2c2c |
| Light | #ffffff | #ffffff at 75 percent |
| Accent | #a6a7dc | #8b8cc7 |
| Good | #92c353 | 90 percent alpha |
| Warning | #f8d22a | 90 percent alpha |
| Attention | #d74654 | 90 percent alpha |

On the accent, good, attention and warning container styles, the dark theme file switches Default to #201f1f. This keeps text readable on the pastel backgrounds. Mark: documented.

### 2.6 Contrast we computed from those values
Computed with the WCAG relative luminance formula. Mark: inferred (calculation, not a published figure). Formula source: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html

| Pair | Ratio |
|---|---|
| Light default #252424 on #ffffff | 15.48 |
| Light accent #6264a7 on #ffffff | 5.38 |
| Light attention #c4314b on #ffffff | 5.40 |
| Light good #92c353 on #ffffff | 2.07 (fails 4.5) |
| Light warning #f8d22a on #ffffff | 1.47 (fails) |
| Dark default #ffffff on #2d2c2c | 13.92 |
| Dark accent #a6a7dc on #2d2c2c | 6.09 |
| Dark good #92c353 on #2d2c2c | 6.73 |
| Dark warning #f8d22a on #2d2c2c | 9.44 |
| Dark attention #d74654 on #2d2c2c | 3.24 (passes only for large text) |
| #818181 icon on #ffffff | 3.90 |
| #818181 icon on #2d2c2c | 3.57 |

- Effect: Good and Warning text colors fail on a white card in light mode. Use them for large text or pair with an icon and a label. Mark: inferred.
- Alpha values were ignored for the subtle colors in this table. Subtle text at 75 percent still computes near 5.5:1 on white. Mark: inferred, approximate.
- Dark attention at 3.24 fails for body text. Use bold at 18.5 px or larger, or use an icon plus text. Mark: inferred.

### 2.7 Width groups and px ranges
- Four width groups: Wide, Standard, Narrow, Very narrow. Mark: documented. Source: https://adaptivecards.microsoft.com/content/responsive-layout.md
- Very narrow means compact side panels, such as the Teams meeting chat pane. Narrow means a phone in portrait. Standard means a desktop chat, the typical case. Wide means landscape phone or tablet, or a chat or channel with full width on. Mark: documented. Same source.
- The hub says the px brackets for Teams are in a graphic (`responsive-sizes-{{theme}}.png`). The graphic is not machine readable. Mark: documented that it exists, values not read.
- The renderer library defaults are `hostWidthBreakpoints = { veryNarrow: 216, narrow: 345, standard: 500 }`. A width at or below 216 px is VeryNarrow. Up to 345 is Narrow. Up to 500 is Standard. Above 500 is Wide. Mark: documented for the library, source https://adaptivecards.microsoft.com/main.bundle.js (hub bundle code `getHostWidthForPixelWidth`). Whether the Teams client uses the same values is not confirmed. Mark: inferred.
- A Teams forum report says channel message cards render in a bubble about 448 px wide. Mark: inferred, a user report and not a primary source. See Gaps.
- A card can opt in to full width with `"msteams": { "width": "Full" }`. Test it in narrow places, such as the meeting side panel. Mark: documented. Source: https://learn.microsoft.com/en-us/microsoftteams/platform/task-modules-and-cards/cards/cards-format

## 3. Adaptive Cards guidance, and the Teams format page

### 3.1 Design best practices (hub)
Source for 3.1: https://adaptivecards.microsoft.com/content/design-best-practices.md (hub topic design-best-practices). Mark: documented.
- Clarity: include only details that matter to the context and actions. Do not clutter.
- Hierarchy: use font size, color and placement. The main message or call to action must be prominent and easy to scan. Do not give every element equal weight.
- Interactivity: keep interactions simple. Too many buttons and inputs overwhelm users.
- Accessibility: contrast is the author's job in some cases, such as text over a background image. Use text colors with at least 4.5:1 contrast, for example the light and dark colors.
- Localization: the framework does not fully localize. Use the DATE and TIME functions for dates and times.
- Responsive: design for wide, standard, narrow and very narrow. Do not use one layout for all widths without testing.
- Progressive disclosure: lead with the most relevant information. Use truncation, show more and less, and collapsible sections.
- Illustrations: the framework does not support theme-specific images. Simplify visuals, pick colors that work in both themes, try neutral colors, and skip image shadows.
- Primary buttons: use them for significant actions such as approvals. Do not overuse them. Use secondary buttons for lesser actions.
- Icons: prefer the catalog Icon element. It adapts to the theme and scales. For custom icons, use simple clear shapes, avoid fine detail, and use #818181 as the main color for mostly monochrome icons. Use a transparent PNG at 2x size. Test in light and dark.

### 3.2 Responsive layout (hub)
Source for 3.2: https://adaptivecards.microsoft.com/content/responsive-layout.md. Mark: documented.
- Host sets the card width. It changes with context.
- `targetWidth` goes on any element. Values: veryNarrow, narrow, standard, wide, plus `atLeast:` and `atMost:` forms. No `targetWidth` means always visible.
- Worked pattern: hide the avatar at very narrow. Move the secondary text under the name at narrow. Show it beside the name at standard and above.
- Container layouts (`Layout.Stack`, `Layout.Flow`, `Layout.AreaGrid`) take their own `targetWidth`. Source: https://learn.microsoft.com/en-us/microsoftteams/platform/task-modules-and-cards/container-layouts. Mark: documented.
- Per that page, `atLeast:standard` is about the typical Teams chat width. Mark: documented, same source.

### 3.3 Teams page "Format cards in Teams"
Source for 3.3: https://learn.microsoft.com/en-us/microsoftteams/platform/task-modules-and-cards/cards/cards-format (updated 2026-10-23 per its header, and marked legacy). Mark: documented unless noted.
- Markdown works in `TextBlock`, `Fact.Title` and `Fact.Value`. Supported: bold, italic, ordered and unordered lists, hyperlinks. HTML is not supported in Adaptive Cards.
- Markdown not supported: headers, tables, images, preformatted text, blockquotes.
- Use `\r` or `\n` for newlines in lists. Use `\n\n` for newlines elsewhere in a TextBlock.
- Inline images: png, jpg or gif. Keep within 1024 by 1024 px and under 1 MB. Animated gifs are not supported. (This line is in the section on cards generally. Whether it binds data URI images in Adaptive Cards is not confirmed. Mark: inferred.)
- Message size: 28 KB for incoming webhooks, 100 KB for a bot message. (You already know the 28 KB figure.)
- `Icon` element: Fluent icons by `name`. Sizes xxSmall, xSmall, Small, Medium, Large, xLarge, xxLarge. Default Standard. Colors Dark, Light, Accent, Good, Warning, Attention. Style Filled or Regular. Action `iconUrl` takes `icon:<name>[,regular|filled]`.
- `roundedCorners` works on Container, ColumnSet, Column and Table. Image `style: roundedCorners` rounds images. `showBorder` is available on containers.
- `maxHeight` (a `<number>px` value) makes a container scroll. Use it with care. Mark: documented, advice inferred.
- `CodeBlock` works only in Teams web and desktop. Only 10 lines preview.
- Teams mobile does not scroll wide content sideways like desktop. Source: https://learn.microsoft.com/en-us/microsoftteams/platform/task-modules-and-cards/cards/design-effective-cards. Mark: documented.
- Rendering differs between desktop and mobile clients. Mark: documented, same page 3.3.

### 3.4 Legacy Teams design page (summary only)
Source: https://learn.microsoft.com/en-us/microsoftteams/platform/task-modules-and-cards/cards/design-effective-cards. You already hold its main rules. Extra items found there, all documented:
- Anatomy: header, body copy, primary actions.
- Cards designed for narrow screens scale up well. The reverse is not true.
- Use `width: auto` on the button column, `stretch` on the input column. Do not set all columns to auto.
- Use fixed `px` widths for numbers and percentages. Do not exceed available width.
- Images: design for high DPI. Show a 100 px image at 50 px, not the reverse. Do not pad images. Use transparent backgrounds. Do not add fixed background colors unless they must show.
- Use `style` on containers only to emphasize, `selectAction` for tap targets, and `ToggleVisibility` for collapsing. Do not use containers for other reasons.
- Frequency: send few cards. Old cards scroll away and add noise.

### 3.5 Badge
- A Badge shows an icon, text or both over a colored background in compact form. Mark: documented. Source: https://devblogs.microsoft.com/microsoft365dev/introducing-the-adaptive-cards-documentation-hub-and-new-adaptive-cards-updates/
- The hub's Icon page says an icon can sit inside a badge element. Source: https://adaptivecards.microsoft.com/content/icon.md. Mark: documented.
- We found no hub page text for Badge properties, and no Teams page about it. See Gaps.

### 3.6 Icon guidance (hub)
Source: https://adaptivecards.microsoft.com/content/icon.md and https://adaptivecards.microsoft.com/content/icons.md. Mark: documented.
- Icons are SVGs, monochrome, regular or filled, in eight sizes. They follow the host theme.
- Use `Icon` instead of custom image icons where you can. Use icons sparingly and with purpose. Scale them to context. Avoid icons that are too large or too small.
- Catalog icons in `iconUrl`: `icon:Calendar` or `icon:Calendar,filled`.
- Custom icons are for branding, missing metaphors and multicolor art. Design inside a square and keep the aspect ratio.

### 3.7 What Teams does not support (collected)
- HTML in Adaptive Card text. Markdown headers, tables, images, preformatted text, blockquotes. Source: section 3.3 page. Mark: documented.
- Theme-specific images. Source: https://adaptivecards.microsoft.com/content/design-best-practices.md. Mark: documented.
- Full localization. Same source. Mark: documented.
- Animated gif inline images. Section 3.3 page. Mark: documented.
- Hex colors and font choice in cards: not found stated on a page, but the host config has no author-side color or font property. Mark: inferred (you gave this as known).

## 4. WCAG 2.2 level AA for a chat card
Each item cites its Understanding page. All requirement text is documented. The "card" lines are inferred application.

### 1.1.1 Non-text Content (Level A, required for AA)
Source: https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html
- Requirement: all non-text content has a text alternative that serves the equivalent purpose.
- Exceptions: controls need a name, time-based media and tests and sensory content need a descriptive identity, CAPTCHA, and decoration that assistive technology can ignore.
- Card: give every `Image` an `altText`. An image of text needs `altText` equal to its words. Mark: inferred. Mark decoration images with an empty or no alt so readers skip them. Mark: inferred (the exception exists, the Adaptive Card mechanism is not confirmed).

### 1.4.3 Contrast (Minimum)
Source: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
- Requirement: 4.5:1 for text and images of text. 3:1 for large text, which is 18 pt (about 24 px) or 14 pt bold (about 18.5 px). No rounding.
- Exceptions: inactive controls, pure decoration, invisible text, text in a picture with other significant content, and logotypes.
- Card: text drawn inside an image counts as text here. It needs 4.5:1 in both Teams themes. A fixed background in the image helps, because the host cannot recolor it. Mark: inferred.

### 1.4.5 Images of Text
Source: https://www.w3.org/WAI/WCAG22/Understanding/images-of-text.html
- Requirement: if the technology can do the visual presentation, use real text, not images of text.
- Allowed when: (a) Customizable, the image of text can be visually customized to the user's needs, or (b) Essential, a particular presentation of text is essential to the information. Logotypes count as essential.
- Not images of text: pictures with significant other visual content, such as graphs, screenshots and diagrams.
- Met when the same text also appears as real text next to the image. The criterion targets images used instead of text.
- Card: Adaptive Cards cannot set hex colors or fonts, so a designer who wants a custom look may draw text in an image. That use fails 1.4.5 unless the design is essential, or the same words also appear as real card text. Mark: inferred. Safe rule: keep the card's key facts in `TextBlock`s. Use image text for decoration around them, for data in a chart or diagram, or for a logo. Mark: inferred.
- Note that 1.4.5 is not met by adding `altText` alone. Alt text satisfies 1.1.1. Mark: inferred from the two pages above.

### 1.4.10 Reflow
Source: https://www.w3.org/WAI/WCAG22/Understanding/reflow.html
- Requirement: no loss of content or function and no two-dimensional scrolling at 320 CSS px width (vertical scrolling content) or 256 CSS px height (horizontal scrolling content).
- Exception: parts that need two-dimensional layout for meaning, such as maps, diagrams, video, games, presentations and data tables.
- Card: a card at very narrow width must still work. Use `wrap: true`, `targetWidth` and stacked layouts. Treat a wide image as a diagram only if it truly needs its width, and provide the key data in text too. Mark: inferred.

### 1.4.11 Non-text Contrast
Source: https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html
- Requirement: 3:1 against adjacent colors for UI component visuals and states, and for graphic parts needed to understand content.
- Exceptions: inactive components, user agent styling, essential graphics such as logos and photos, graphics whose information is also shown as text, and pure decoration.
- Card: icons, chart marks and the borders of drawn buttons need 3:1 in both themes. The Teams custom icon color #818181 computes to 3.90 on white and 3.57 on #2d2c2c (section 2.6). That passes. Mark: inferred. Source for #818181: https://adaptivecards.microsoft.com/content/design-best-practices.md (documented).

### 1.4.12 Text Spacing
Source: https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html
- Requirement: nothing is lost when a user sets line height to 1.5 times the font size, paragraph spacing to 2 times, letter spacing to 0.12 times and word spacing to 0.16 times.
- Exception: scripts that do not use one of these properties may meet it with the properties they do use.
- Card: this applies to real text that the user can restyle. The Teams client controls that. Text in an image cannot respond to it. That is one more reason to keep key facts as real text. Mark: inferred. Leave slack in fixed-height containers. Mark: inferred.

### 2.5.8 Target Size (Minimum)
Source: https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html
- Requirement: pointer targets are at least 24 by 24 CSS px.
- Exceptions: spacing (a 24 px circle on each small target does not overlap another target), an equivalent control elsewhere, targets inside a sentence, targets sized by the user agent, and essential presentation.
- Card: Teams draws the action buttons, so that exception probably covers them. Mark: inferred. A tappable `Icon` or `Image` with a `selectAction` is author-sized. Make it at least 24 px square. Fluent suggests 44 px (section 1.2). Mark: inferred.

## 5. Typography fundamentals
Source for all: Matthew Butterick, Practical Typography. Mark: documented unless noted.

### Line length
- Aim for an average of 45 to 90 characters per line, spaces included. Shorter lines are easier to read. On long lines the eye must travel far to find the next line. Source: https://practicaltypography.com/line-length.html
- Card: a 14 px Segoe UI line in a standard Teams card fits about 50 to 70 characters. Mark: inferred, from typical average glyph width and not measured. Short card lines are fine.

### Line height
- For most text the best line spacing is 120 to 145 percent of the point size. Single spacing is dense. Double is too loose. Source: https://practicaltypography.com/line-spacing.html
- Fluent body 14/20 is 143 percent. Caption 12/16 is 133 percent. Both sit inside Butterick's range. Mark: inferred, computed from section 1.1.

### Weight contrast versus size contrast
- Butterick advises the smallest size step that makes a visible difference, such as half a point to one point. Use bold, not italic, and choose one. Space above and below is the best way to emphasize a heading. Limit levels to three, and two is better. Source: https://practicaltypography.com/headings.html
- Bold and italic are alternatives. If everything is emphasized, nothing is. Avoid whole paragraphs in bold. In sans serif faces, use bold and skip italic. Source: https://practicaltypography.com/bold-or-italic.html
- Card: the Teams host gives few size steps (12, 14, 18, 24 px, with Medium equal to Default). Build hierarchy with weight (Bolder is 600), color (isSubtle) and space, and use size sparingly. Mark: inferred, from the sources above and section 2.2.

## Gaps
- Teams px brackets for VeryNarrow, Narrow, Standard and Wide. The hub shows them only as an image. The 216, 345 and 500 px values are renderer library defaults. We could not confirm that Teams uses them.
- The Teams host config JSON is dated 2021-05-12. We found no newer Teams config in the repo. The live client may differ in sizes, weights and colors.
- The Badge element. No hub text, schema page or Teams page for its properties was reachable. The schema URL https://adaptivecards.io/schemas/adaptive-card.json returned a redirect that we did not follow. Check the 1.6 schema directly before relying on Badge.
- Numeric Fluent type weights and token names. The Fluent page gives style names only. The 400, 600 and 700 mapping is inferred.
- Fluent brand and neutral hex values. We did not read the color token pages. Teams brand in the host config is accent #6264a7 (light) and #a6a7dc (dark).
- Whether the 1024 px and 1 MB inline image limit applies to data URI images in Adaptive Cards.
- The effective characters per line in a Teams card. We did not measure it.
- Whether Teams honors `altText` empty values to hide decorative images.
- The Teams message bubble width (about 448 px) comes from a forum post. We did not read the post itself.
