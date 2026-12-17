"""Card patterns: six archetypes built from cardkit components.

Each function returns a finished card. Pick the pattern by the card's one job:

| Pattern            | Job                                          | Microsoft starter type |
|--------------------|----------------------------------------------|------------------------|
| update             | Tell someone something changed               | Thumbnail              |
| decision_request   | Get an answer from named people              | Request ticket         |
| approval           | Send an approver to approve in the source    | Request ticket         |
| status_digest      | Show the state of several items at once      | List, Digest           |
| alert              | Report something broken or blocked           | (status emphasis)      |
| metric_summary     | Report one number that matters               | Hero (number)          |

Run this file to write one sample card per pattern into a folder:

    python3 patterns.py OUT_DIR

The flow posts with "Post card in a chat or channel", which collects no response. So no
pattern uses Action.Submit or Action.Execute. A decision happens where it is recorded,
and the card links there.
"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cardkit import (  # noqa: E402
    ask, body_text, brand_band, card, display, facts, item_list, list_item, meta,
    metric, open_url, save, show_card, status, text, title,
)


def update(context, headline, summary, fact_pairs, action):
    """Something changed. One headline, one summary, the facts, one link."""
    return card(
        [brand_band(), meta(context), title(headline), body_text(summary), facts(fact_pairs)],
        [action],
        speak=f"{context}. {headline}.",
    )


def decision_request(context, question, summary, who, ask_text, fact_pairs, actions):
    """Named people owe an answer. The question is the headline. One highlighted ask."""
    return card(
        [
            brand_band(), meta(context), display(question), body_text(summary),
            ask(who, ask_text), facts(fact_pairs),
        ],
        actions,
        speak=f"{context}. {question} {who}, {ask_text}",
    )


def approval(context, headline, fact_pairs, note, approve_url, details=None):
    """An approver must act in the system of record. The card links there."""
    acts = [open_url("Review", approve_url)]
    if details:
        acts.append(show_card("Show details", details))
    body = [brand_band(), meta(context), title(headline), facts(fact_pairs, space="group")]
    if note:
        body.append(body_text(note))
    return card(body, acts, speak=f"{context}. {headline}. Approval needed.")


def status_digest(context, headline, rows, action, summary=None):
    """Several items and their state. Rows are list_item() results."""
    body = [brand_band(), meta(context), title(headline)]
    if summary:
        body.append(body_text(summary))
    body.append(item_list(rows))
    return card(body, [action], speak=f"{context}. {headline}.")


def alert(context, kind, label, detail, fact_pairs, actions):
    """Something is broken or blocked. The status block leads, right under the band."""
    return card(
        [brand_band(), meta(context), status(kind, label, detail, space="tight", role="title"), facts(fact_pairs)],
        actions,
        speak=f"{context}. {label}. {detail}",
    )


def metric_summary(context, headline, value, label, note, fact_pairs, action):
    """One number that matters. It is the largest thing on the card."""
    return card(
        [brand_band(), meta(context), text(headline, "label", "tight"),
         metric(value, label, note, space="tight"), facts(fact_pairs)],
        [action],
        speak=f"{context}. {headline}: {value} {label}.",
    )


# Samples ----------------------------------------------------------------------------

# Placeholder targets and names for the sample cards. No real system or person.
DEMO = "https://example.com/requests"
TRACKER = "https://example.com/work/"


def samples():
    return {
        "update": update(
            "Supplier records · Supplier record",
            "Example Supply Co. moved to approved",
            "Procurement approved the supplier on Dec 16. They can now receive purchase orders.",
            [("Supplier", "Example Supply Co."), ("Approved by", "Procurement"),
             ("Effective", "Dec 16, 2026")],
            open_url("Open supplier", DEMO),
        ),
        "decision_request": decision_request(
            "Research task · Due Thu, Dec 17",
            "Where should old supplier documents live?",
            "8,300 documents (16.5 GB) are coming over from the old system. Archiving them "
            "once is simple. Moving files to the archive as they age means changing every "
            "link the new system holds to them.",
            "the records team",
            "When does a file count as old: by created date or by termination date? "
            "And should old files move at all?",
            [("Task", "1234 Research the document archive"), ("Owner", "Sample Owner")],
            [open_url("Open the task", f"{TRACKER}1234"),
             show_card("6 questions", [text(
                 "1. Does library size slow down opening a file by link?\n"
                 "2. What happens to a file's link when it moves?\n"
                 "3. Can archive be a label instead of a move?\n"
                 "4. If a move is needed, what order is safe?\n"
                 "5. Should the system link through its own API instead?\n"
                 "6. How do the two storage options compare on permissions?")])],
        ),
        "approval": approval(
            "Supplier records · Supplier request SR-0000",
            "New supplier request from Example Supply Co.",
            [("Requested by", "Sample Requester"), ("Category", "Trade"),
             ("Region", "North"), ("Due", "Fri, Dec 18")],
            "The safety standing is current. The duplicate check found no match.",
            DEMO,
            details=[text("Sample detail text for the request.")],
        ),
        "status_digest": status_digest(
            "Supplier records · Daily status · Dec 16",
            "3 supplier requests need attention",
            [
                list_item("SR-0001 Example Supply Co.", "Waiting on the safety check · 2 days", "caution", DEMO),
                list_item("SR-0002 Sample Services LLC", "Blocked: tax form missing", "danger", DEMO),
                list_item("SR-0003 Demo Industrial", "Approved today", "good", DEMO),
            ],
            open_url("Open queue", DEMO),
            summary="Two requests are stalled. One cleared today.",
        ),
        "alert": alert(
            "Supplier service · QA",
            "danger",
            "Supplier lookups are failing",
            "The supplier directory has answered 502 since 2:10 PM MT.",
            [("Since", "2:10 PM MT"), ("Impact", "New supplier requests cannot start"),
             ("Owner", "Sample Owner")],
            [open_url("Open the log", DEMO)],
        ),
        "metric_summary": metric_summary(
            "Document migration",
            "Old system document migration",
            "8,300",
            "documents ready to move",
            "16.5 GB in total. One more source is still to count.",
            [("Source", "Old document library"), ("Target", "To be decided")],
            open_url("Open story", f"{TRACKER}1233"),
        ),
    }


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    out.mkdir(parents=True, exist_ok=True)
    for name, c in samples().items():
        save(c, out / f"{name}.json")
