"""Card kit: tokens, components and a linter for Teams Adaptive Cards.

Import it from a card script. PLUGIN_ROOT is the folder of the teams-card-design plugin:

    import sys; sys.path.insert(0, "PLUGIN_ROOT/scripts")
    from cardkit import *

    c = card(
        body=[brand_band(), meta("Research task"), display("Where should..."),
              body_text("..."), ask("the records team", "When does a file count as old?"),
              facts([("Task", "[1234](https://...)")])],
        actions=[open_url("Open the task", "https://..."), show_card("Show details", [...])],
        speak="...",
    )
    save(c, "card.json")      # writes the card and prints lint results

Lint a card file from the shell:

    python3 cardkit.py lint card.json

Every component takes its sizes from the tokens in `references/foundations.md`. Change
a token here and every card follows. The brand band comes from the local config file
(cardconfig.py). With no brand in that file, brand_band() returns None and card() drops
it. Standard library only.
"""

import base64
import json
import pathlib
import struct
import sys
import zlib

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cardconfig  # noqa: E402

SIZE_LIMIT = 26_000

# Tokens -----------------------------------------------------------------------------

TYPE = {
    "display": {"size": "ExtraLarge", "weight": "Bolder"},
    "title": {"size": "Large", "weight": "Bolder"},
    "label": {"weight": "Bolder"},
    "body": {},
    "meta": {"size": "Small", "isSubtle": True},
}

SPACE = {
    "none": "None",
    "tight": "Small",
    "related": "Default",
    "group": "Medium",
    "section": "Large",
}

SURFACE = {
    "quiet": "emphasis",
    "highlight": "accent",
    "good": "good",
    "caution": "warning",
    "danger": "attention",
}

# Icon names. Each one rendered in the Designer on 2026-12-16 (teams-measured.md). Add a
# name only after it renders. The Designer draws glyphs late, so wait before judging.
ICON = {
    "ask": "QuestionCircle",
    "good": "CheckmarkCircle",
    "caution": "Warning",
    "danger": "ErrorCircle",
    "info": "Info",
    "due": "Clock",
    "person": "Person",
    "open": "Open",
}

# Status marker colors: a filled circle in the host's status colors. In light theme Good
# (2.07:1) and Warning (1.47:1) fail the 3:1 of WCAG 1.4.11, so a marker never stands
# alone. The row says the state in a word, and the card carries a legend. WCAG 1.4.11
# exempts a graphic whose information is also shown as text. standards.md, 2.6.
MARKER = {
    "good": "Good",
    "caution": "Warning",
    "danger": "Attention",
}
MARKER_ICON = "Circle"

# Highlight blocks (ask, status) carry a border and rounded corners. In Teams light theme
# their fills turn near-white, and the border keeps the block visible. Fluent: never let
# color be the only signal. Measured need: teams-measured.md, light theme, 2026-12-16.
FRAME = {"showBorder": True, "roundedCorners": True}


# Helpers ----------------------------------------------------------------------------

def _spacing(space):
    return {"spacing": SPACE[space]} if space else {}


def _solid_png(rgb):
    def chunk(kind, data):
        body = kind + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body))

    png = (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(b"\x00" + bytes(rgb)))
        + chunk(b"IEND", b"")
    )
    return "data:image/png;base64," + base64.b64encode(png).decode()


def _file_uri(path):
    return "data:image/png;base64," + base64.b64encode(pathlib.Path(path).read_bytes()).decode()


def text(t, role="body", space=None, **extra):
    """A TextBlock in one type role. Always wraps."""
    return {"type": "TextBlock", "text": t, "wrap": True, **TYPE[role], **_spacing(space), **extra}


# Components -------------------------------------------------------------------------

def brand_band():
    """The one brand mark: a band in the brand color, with the logo if one is set.

    The brand comes from the local config file. With no brand there, this returns None,
    and card() drops it. First element only.
    """
    b = cardconfig.brand()
    if not b:
        return None
    band = {
        "type": "Container",
        "bleed": True,
        "backgroundImage": {"url": _solid_png(b["rgb"]), "fillMode": "Repeat"},
        "items": [],
    }
    if "logo" not in b:
        band["minHeight"] = "16px"  # a band with no logo still draws. teams-measured.md
    else:
        band["items"].append(
            {"type": "Image", "url": _file_uri(b["logo"]), "width": b["logo_width"], "altText": b["logo_alt"]}
        )
    return band


def meta(t, space="group"):
    return text(t, "meta", space)


def display(t, space="tight"):
    return text(t, "display", space)


def title(t, space="tight"):
    return text(t, "title", space)


def body_text(t, space="group"):
    return text(t, "body", space)


def ask(who, question, space="section"):
    """The one highlighted block: a decision or answer a named person owes.

    The icon carries the emphasis in light theme, where `accent` turns pale. Fluent: never
    let color be the only signal.
    """
    return {
        "type": "Container",
        "style": SURFACE["highlight"],
        **FRAME,
        **_spacing(space),
        "items": [
            {
                "type": "ColumnSet",
                "columns": [
                    {"type": "Column", "width": "auto", "items": [icon(ICON["ask"], color="Accent", filled=True)]},
                    {
                        "type": "Column",
                        "width": "stretch",
                        "items": [
                            text(f"Needs an answer from {who}", "label"),
                            text(question, "body", "tight"),
                        ],
                    },
                ],
            }
        ],
    }


def icon(name, size="Small", color=None, filled=False):
    i = {"type": "Icon", "name": name, "size": size, "fallback": "drop"}
    if filled:
        i["style"] = "Filled"
    if color:
        i["color"] = color
    return i


def status(kind, label, detail=None, space="section", role="label"):
    """A status block: surface plus icon plus word. kind is good, caution or danger.

    Use role="title" when the status is the card's headline, as in an alert.
    """
    items = [text(label, role)]
    if detail:
        items.append(text(detail, "body", "none"))
    return {
        "type": "Container",
        "style": SURFACE[kind],
        **FRAME,
        **_spacing(space),
        "items": [
            {
                "type": "ColumnSet",
                "columns": [
                    {"type": "Column", "width": "auto", "items": [icon(ICON[kind], filled=True)]},
                    {"type": "Column", "width": "stretch", "items": items},
                ],
            }
        ],
    }


def facts(pairs, space="group"):
    """Label and value pairs. Values may hold markdown links."""
    return {
        "type": "FactSet",
        **_spacing(space),
        "facts": [{"title": k, "value": v} for k, v in pairs],
    }


def metric(value, label, note=None, space="group"):
    """One key number. The number is display weight, its label is meta."""
    items = [text(value, "display", "none", id=f"metric-{label}"), text(label, "meta", "none")]
    if note:
        items.append(text(note, "body", "tight"))
    return {"type": "Container", **_spacing(space), "items": items}


def marker(kind):
    """A small filled circle in a status color. Pair it with a state word and a legend."""
    return icon(MARKER_ICON, size="xSmall", color=MARKER[kind], filled=True)


def legend(pairs, space="tight"):
    """A one-line key for status markers. pairs is a list of (kind, word), at most 3.

    Hidden at very narrow width, where three keys break their words in half (seen in the
    Designer on 2026-12-17). The state word on each row carries the meaning there.
    """
    cols = [
        {
            "type": "Column",
            "width": "auto",
            "items": [
                {
                    "type": "ColumnSet",
                    "columns": [
                        {"type": "Column", "width": "auto", "verticalContentAlignment": "Center",
                         "items": [marker(kind)]},
                        {"type": "Column", "width": "auto", "spacing": SPACE["tight"],
                         "verticalContentAlignment": "Center", "items": [text(word, "meta")]},
                    ],
                }
            ],
        }
        for kind, word in pairs[:3]
    ]
    return {"type": "ColumnSet", "targetWidth": "atLeast:Narrow", **_spacing(space), "columns": cols}


def list_item(name, detail=None, kind=None, url=None, space="related", mark=None):
    """One row of a list: optional status icon, a label line and a meta line.

    mark puts a status marker at the right edge instead of an icon at the left. Start the
    detail line with the state word, so the marker never carries meaning alone.
    """
    lines = [text(f"[{name}]({url})" if url else name, "label")]
    if detail:
        lines.append(text(detail, "meta", "none"))
    cols = []
    if kind:
        cols.append({"type": "Column", "width": "auto", "items": [icon(ICON[kind])]})
    cols.append({"type": "Column", "width": "stretch", "items": lines})
    if mark:
        cols.append({"type": "Column", "width": "auto", "verticalContentAlignment": "Center",
                     "items": [marker(mark)]})
    return {"type": "ColumnSet", **_spacing(space), "columns": cols}


def item_list(rows, heading=None, space="section"):
    """A quiet surface holding list rows."""
    items = ([text(heading, "label")] if heading else []) + rows
    return {"type": "Container", "style": SURFACE["quiet"], **_spacing(space), "items": items}


# Actions ----------------------------------------------------------------------------

def open_url(label, url, icon_name="Open"):
    a = {"type": "Action.OpenUrl", "title": label, "url": url}
    if icon_name:
        a["iconUrl"] = f"icon:{icon_name}"
    return a


def show_card(label, body):
    return {"type": "Action.ShowCard", "title": label, "card": {"type": "AdaptiveCard", "body": body}}


# Card -------------------------------------------------------------------------------

def card(body, actions=(), speak=None, fallback=None):
    c = {
        "type": "AdaptiveCard",
        "$schema": "http://adaptivecards.io/schemas/adaptive-card.json",
        "version": "1.5",
        "body": [b for b in body if b is not None],
    }
    if actions:
        c["actions"] = list(actions)
    if speak:
        c["speak"] = speak
    if fallback or speak:
        c["fallbackText"] = fallback or speak
    return c


def save(c, path):
    path = pathlib.Path(path)
    path.write_text(json.dumps(c, indent=2), encoding="utf-8")
    problems = lint(c)
    size = len(json.dumps(c, separators=(",", ":")).encode())
    print(f"wrote {path} ({size} bytes)")
    for p in problems:
        print("  lint:", p)
    if not problems:
        print("  lint: clean")
    return problems


# Linter -----------------------------------------------------------------------------

def _walk(node):
    if isinstance(node, dict):
        yield node
        for v in node.values():
            yield from _walk(v)
    elif isinstance(node, list):
        for v in node:
            yield from _walk(v)


def lint(c):
    """The checklist items a script can check. Judgment items live in critique.md."""
    out = []
    nodes = list(_walk(c.get("body", [])))
    size = len(json.dumps(c, separators=(",", ":")).encode())
    if size > SIZE_LIMIT:
        out.append(f"card is {size} bytes, over {SIZE_LIMIT}")
    if not c.get("speak"):
        out.append("no speak")
    if not c.get("fallbackText"):
        out.append("no fallbackText")
    acts = c.get("actions", [])
    if not 1 <= len(acts) <= 3:
        out.append(f"{len(acts)} actions, want 1 to 3")
    for a in acts:
        limit = 14 if a.get("iconUrl") else 18
        if len(a.get("title", "")) > limit:
            out.append(f"action label {a['title']!r} over {limit} characters, truncates on a phone")
    highlights = 0
    titles = 0
    for n in nodes:
        t = n.get("type")
        if t == "TextBlock":
            if not n.get("wrap"):
                out.append(f"TextBlock without wrap: {n.get('text', '')[:40]!r}")
            if n.get("size") == "Medium":
                out.append("size Medium (equals Default in Teams)")
            if n.get("weight") == "Lighter":
                out.append("weight Lighter (200 in Teams)")
            if n.get("color") in ("Good", "Warning", "Attention"):
                out.append(f"status color {n['color']} on text, use a status block")
            heading = n.get("size") in ("Large", "ExtraLarge") and n.get("weight") == "Bolder"
            if heading and not str(n.get("id", "")).startswith("metric-"):
                titles += 1
        if t == "Image" and "altText" not in n:
            out.append("Image without altText")
        if t == "Container" and n.get("style") == "accent":
            highlights += 1
        if t == "ColumnSet" and len(n.get("columns", [])) > 3:
            out.append("ColumnSet with more than 3 columns")
    if highlights > 1:
        out.append(f"{highlights} highlight (accent) blocks, want at most 1")
    if titles > 1:
        out.append(f"{titles} headings (display or title), want 1")
    return out


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "lint":
        c = json.loads(pathlib.Path(sys.argv[2]).read_text(encoding="utf-8"))
        problems = lint(c)
        print("\n".join(problems) if problems else "clean")
        sys.exit(1 if problems else 0)
    print(__doc__)
