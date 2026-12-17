# The brand layer

Written 2026-12-16. The brand is a light touch on a card that otherwise follows the host
theme and industry standards. Your organization's brand guide is the source of truth for
colors and logo use. This file says only how much brand a Teams card carries, and how.

## Why only a light touch

A Teams card renders inside Microsoft's own interface, in the reader's chosen theme. The
host owns the type, the text colors and the button styles. A card that fights the host
looks like an advertisement and loses the reader's trust. So the brand marks the card as
your organization's work and then steps back.

## Where the brand comes from

The plugin holds no brand. Each person sets one in the local config file, under `brand`:
a hex `color`, and an optional `logo` file with its `logo_alt` text and `logo_width`. The
plugin README shows the file. `brand_band()` reads it. With no brand in the config,
`brand_band()` returns nothing and the card has no mark, which is correct.

## The default: one header band

Start here. Put the horizontal logo, 150 px wide, in a Container with `bleed: true` and a
solid `backgroundImage` in the brand color, as the first element of the card. Choose a
logo version that your brand guide allows on that color. A dark logo on a mid-tone color
works well. The band marks the card in one element and leaves the body to the host.

Seen working in the Designer at all four widths for card v8 on 2026-12-16, with a navy
logo on a mid-tone blue. Card v7 used a blue band plus a separate navy logo chip, and in
Teams the chip competed with the navy `accent` block.

A band with a color and no logo uses `minHeight`. Nobody has seen that exact form in
Teams yet. Preview it first.

## What a card may carry

Use at most two of these on one card. The header band above counts as one.

1. **One brand accent color.** Use it for the one element that must be seen, such as a
   thin rule above the header or one marker in a diagram. It replaces any other accent
   color. Never use it for body text, because the host owns text color.
2. **The horizontal logo as a signature.** Use a logo version that reads on a dark
   ground, on a dark brand color. That kind of pairing reads the same in light and dark
   themes. Keep the logo at or above the minimum size in your brand guide. Give it the
   clear space that the guide asks for. Place it in the header or footer corner, never
   centered, and never overlapped. A small PNG costs about 6 KB as a data URI.
3. **One icon from your brand icon set**, recolored to the brand color or white, when it
   says something true about the content. Prefer a Fluent icon (the `Icon` element or
   `iconUrl` on an action) for interface meaning such as open, link or calendar. A brand
   set is for industry meaning.

## How to get a hex color into a card

Adaptive Cards accept no hex color on text or containers. Three routes exist.

- **`Image.backgroundColor`** takes a hex string and fills behind a transparent image. Not
  yet tested in Teams. Test it in the preview loop first.
- **A data-URI PNG.** A 1x1 PNG with `fillMode: Repeat` as a `backgroundImage` paints a
  solid color. Measured in Teams on 2026-12-16. For a full-width brand band, put it on a
  Container with `bleed: true` and `minHeight`. It draws about 16 px tall. Seen in the
  Designer for card v7. A stretched Image with a pixel height does not draw a rule. It
  collapses to a dot.
- **Do not use a Column with a pixel width as a rule.** Teams drew a 4 px column about
  45 px wide.

## What the brand does not change

- Text stays in the host font and the host text colors. A brand typeface is not
  available in a card, and an image of text fails WCAG 1.4.5 unless it is a logo.
- Container styles stay host styles. A dark brand color appears only inside the logo.
- Chart and status colors follow the host. A status is information, so it uses `good`,
  `warning` and `attention`, not brand colors.
