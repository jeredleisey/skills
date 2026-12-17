# Preview a card before it reaches Teams

Written 2026-12-16. Use this loop for every version of a card. It costs seconds and needs
nobody's screenshot. Send a card to Teams only when the preview passes.

## Steps

1. Write the card as a plain JSON file, the card object itself and not the flow body.
2. Open `https://adaptivecards.microsoft.com/designer.html` in the built-in browser
   (`preview_start` with that URL).
3. Set the viewport to 1440 x 1000 with `resize_window`. At the pane's own width the card
   canvas is squeezed out of view.
4. Find the file input with `find` and the query `type="file"`. Set the card file on it
   with `file_upload`, origin `https://adaptivecards.microsoft.com`. Do not paste. The
   browser pane cannot read the Mac clipboard, and a paste leaves the editor unchanged.
5. Press Escape to close any open dialog, then click **Preview**. It renders the card at
   four widths at once: very narrow, narrow, standard and wide.
6. Wait three seconds, then take a screenshot. Icon glyphs load late, and an earlier shot
   shows them blank. Critique it against `SKILL.md`. Check the very narrow column
   first. That is the width a phone gives, and the width a desktop screenshot never shows.
7. Read the **Validation** panel too. It flags a missing `speak` and schema problems.
8. Reset the viewport with `resize_window` preset `desktop` when you finish.

## Then post, only if the request asks for it

A post sends a real Teams message as the account that owns the flow's Teams
connection. Skip this section unless the request asks for a post. The script has no
default chat, on purpose.

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/post_card.py" CARD.json --chat 48:notes
```

`48:notes` is that account's own notes chat, the safe target for a test. The script
reads the flow from the local config (see the plugin README). It prints the card size,
the trigger status and the run status. Exit code 0 means the run succeeded. Ask the
person for a Teams screenshot of anything that the Designer cannot show: the Teams
frame, the exact type sizes, and how the card sits beside real messages.

## What the Designer cannot tell you

- It has no Teams host. Its dark theme is close to Teams desktop at standard width, and
  that is a measured impression from two cards, not a guarantee.
- It does not show the Teams card frame.
- It sends nothing to Teams, so it cannot test the flow, the size limit, or `postAs`.
- **It does not send the card anywhere. Measured on 2026-12-16.** The browser network log
  held the same nine static page files before and after a card import and a Preview: the
  page, its stylesheet, four script bundles, two workers and a font. No request carried
  the card. So the preview is not posting, and it is allowed when a request says to save
  the card only. The log covers what the page fetches. It does not prove what a future
  version of the Designer will do, so check the log again if the page changes.
