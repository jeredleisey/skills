# teams-card-design

A Claude Code plugin for Adaptive Cards in Microsoft Teams chats. It gives Claude a design language and the tools to apply it.

## What you get

- **Principles and tokens.** Six principles in priority order, and named type, space, surface and color roles. They come from Fluent 2, Microsoft's Adaptive Card guidance, WCAG 2.2 AA and Nielsen's heuristics.
- **A component kit with a linter.** `scripts/cardkit.py` builds each part of a card from the tokens. `save()` lints each card as it writes it.
- **Six card patterns.** Update, decision request, approval, status digest, alert, and metric summary, in `scripts/patterns.py`.
- **A scored critique rubric.** Nine criteria with anchors and calibrated examples.
- **Measured Teams behavior.** What Teams and the Adaptive Cards Designer did with real cards, in light and dark themes.
- **A preview loop and a posting script.** The preview renders a card at four widths in the browser and sends it nowhere. The posting script sends a card through your own Power Automate flow.

The skill starts when you ask Claude to make, restyle, critique or post a Teams card.

## What it refuses

- The skill posts a card only when your request asks for a post. Building, linting, previewing and critiquing send nothing.
- `post_card.py` has no default chat. You name the chat each time.
- A person named in a card is never permission to send the card to that person.

## Requirements

- Python 3.9 or later. The scripts use the standard library only.
- To post: the Azure CLI, signed in with `az login`, and your own card flow. See [Posting](#posting).

## Install

```
/plugin marketplace add https://github.com/jeredleisey/skills.git
/plugin install teams-card-design@jeredleisey
```

## Configure

The plugin holds no brand and no flow. You keep both in one local JSON file. The default path is `~/.config/teams-card-design/config.json`. To use a different file, set `TEAMS_CARD_CONFIG` to its path. The file and each section in it are optional.

```json
{
  "brand": {
    "color": "#2B6CB0",
    "logo": "logo.png",
    "logo_alt": "Example Co.",
    "logo_width": "150px"
  },
  "flow": {
    "environment": "<Power Automate environment id>",
    "id": "<flow id>"
  }
}
```

- `brand.color` is a hex color. The brand band uses it as its background.
- `brand.logo` is a PNG file. A relative path starts at the folder of the config file. A logo needs `logo_alt`, its alt text. `logo_width` defaults to `150px`.
- With no `brand`, a card has no brand band. That is a valid card.
- `TEAMS_CARD_FLOW_ENVIRONMENT` and `TEAMS_CARD_FLOW_ID` replace the two `flow` values.

A bad value stops the script with a message that names the field and the file.

## Posting

The posting script needs a flow that you build in Power Automate. The flow that this plugin was measured with has two steps:

1. The trigger **When an HTTP request is received**, set so that only your account can trigger it. Its body holds three strings: `chatId`, `postAs` (`User` or `Flow bot`), and `cardJson`, the card as a JSON string.
2. The Teams action **Post card in a chat or channel**. It posts `cardJson` to the chat `chatId` as `postAs`.

The script gets an Entra token from `az login`. It reads the trigger URL from the flow, posts the card, and then reads the newest run of the flow. A 202 from the trigger means only that the flow accepted the request. The run status is the real answer. Exit code 0 means that the run succeeded.

```
python3 <plugin root>/scripts/post_card.py CARD.json --chat 48:notes
```

`48:notes` is the notes chat of the account that owns the flow's Teams connection. It is the safe target for a test post. Use `--dry-run` to check the config and the trigger URL without a post.

With no flow set, the script stops before it calls anything, with the message `No card flow is set`.

The action **Post card in a chat or channel** collects no response. So no pattern uses `Action.Submit` or `Action.Execute`. A card links to the system where the decision is recorded.

## Checks

From the repo root:

```
node --test
node tools/check.mjs
```

`teams-card-design/scripts/cards.test.mjs` runs the Python scripts. It needs Python 3 on the path as `python3` or `python`.

## Evals

The eval cases are in `evals/`. They call a model and cost money. The repo runner `tools/run-evals.mjs` runs the cadre cases only. Run these cases by hand:

```
claude plugin eval teams-card-design --allow-tools Bash --runs 3 --no-publish
```

The case `approval-saved-not-posted` asks for an approval card that is saved and not posted. It passes when the card file holds a valid card with `speak` and wrapped text, the final message reports a clean lint, and no command calls `post_card`.
