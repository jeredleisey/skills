"""Local settings for the card kit and the posting script.

The plugin holds no brand and no flow of its own. Each person keeps both in one JSON
file on their own computer. The default path is:

    ~/.config/teams-card-design/config.json

Set TEAMS_CARD_CONFIG to read a different file. The file and each section are optional:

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

A relative logo path starts at the folder of the config file. The variables
TEAMS_CARD_FLOW_ENVIRONMENT and TEAMS_CARD_FLOW_ID replace the two flow values.
Standard library only.
"""

import json
import os
import pathlib
import re

DEFAULT_PATH = pathlib.Path.home() / ".config" / "teams-card-design" / "config.json"
HEX = re.compile(r"^#[0-9A-Fa-f]{6}$")


class ConfigError(Exception):
    """The config file or a variable holds a value that the kit cannot use."""


def path():
    """The path of the config file. The file does not have to exist."""
    given = os.environ.get("TEAMS_CARD_CONFIG")
    return pathlib.Path(given).expanduser() if given else DEFAULT_PATH


def load():
    """Return the config as a dict. Return an empty dict when the file does not exist."""
    p = path()
    if not p.exists():
        return {}
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise ConfigError(f"{p}: cannot read the config file ({e})") from e
    if not isinstance(data, dict):
        raise ConfigError(f"{p}: the config file must hold one JSON object")
    return data


def brand():
    """Return the brand settings, or None when the config sets no brand.

    The result holds `rgb` (a tuple of three ints), and `logo`, `logo_alt` and
    `logo_width` when the config sets a logo.
    """
    b = load().get("brand")
    if not b:
        return None
    color = b.get("color", "")
    if not HEX.match(color):
        raise ConfigError(f"{path()}: brand.color must be a hex color such as #2B6CB0, not {color!r}")
    out = {"rgb": tuple(int(color[i:i + 2], 16) for i in (1, 3, 5))}
    if b.get("logo"):
        logo = pathlib.Path(b["logo"]).expanduser()
        if not logo.is_absolute():
            logo = path().parent / logo
        if not logo.is_file():
            raise ConfigError(f"{path()}: brand.logo names {logo}, and that file does not exist")
        if not b.get("logo_alt"):
            raise ConfigError(f"{path()}: brand.logo needs brand.logo_alt, the alt text of the logo")
        out.update(logo=logo, logo_alt=b["logo_alt"], logo_width=b.get("logo_width", "150px"))
    return out


def flow():
    """Return (environment id, flow id). Raise ConfigError when either one is missing."""
    f = load().get("flow") or {}
    env = os.environ.get("TEAMS_CARD_FLOW_ENVIRONMENT") or f.get("environment")
    fid = os.environ.get("TEAMS_CARD_FLOW_ID") or f.get("id")
    if not env or not fid:
        raise ConfigError(
            "No card flow is set. Set TEAMS_CARD_FLOW_ENVIRONMENT and TEAMS_CARD_FLOW_ID, "
            f"or put flow.environment and flow.id in {path()}. "
            "The plugin README says what the flow must do."
        )
    return env, fid
