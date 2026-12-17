"""Post an Adaptive Card to a Teams chat through the Power Automate flow.

Usage:
    python3 post_card.py CARD.json --chat CHAT_ID [--post-as User|"Flow bot"]
                         [--dry-run]

The flow is your own Power Automate flow. The plugin README says what it must do.
Its environment id and flow id come from the local config file or from two
variables (cardconfig.py). With neither, the script stops before it calls anything.

The flow's HTTP trigger accepts an Entra token, so this script reads a token from
`az login`. A 202 from the trigger means only that the flow accepted the request.
The script then reads the flow's newest run and reports its status, because the
Teams step can still fail after the 202.

Posting sends a real Teams message as the account that owns the flow's Teams
connection. Run it only when the request asks for a post. --chat has no default, so
a post never goes anywhere by accident.
"""

import argparse
import json
import subprocess
import sys
import time
import urllib.error
import pathlib
import urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import cardconfig  # noqa: E402

API = None  # set in main() from the config
LIMIT = 26_000  # bytes. Microsoft Q&A gives about 28 KB. Keep a margin.


def token():
    out = subprocess.run(
        [
            "az", "account", "get-access-token",
            "--resource", "https://service.flow.microsoft.com/",
            "--query", "accessToken", "-o", "tsv",
        ],
        capture_output=True, text=True,
    )
    tok = out.stdout.strip()
    if not tok:
        sys.exit("az returned no token. Run `az login`, then try again.")
    return tok


def call(method, url, tok=None, body=None):
    data = json.dumps(body).encode() if body is not None else b""
    req = urllib.request.Request(url, data=data or None, method=method)
    if tok:
        req.add_header("Authorization", f"Bearer {tok}")
    req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            raw = r.read().decode()
            return r.status, raw
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode(errors="replace")


def newest_run(tok):
    status, raw = call("GET", f"{API}/runs?api-version=2016-11-01&$top=1", tok)
    if status != 200 or not raw.lstrip().startswith("{"):
        return None
    runs = json.loads(raw).get("value", [])
    return runs[0] if runs else None


def main():
    p = argparse.ArgumentParser()
    p.add_argument("card")
    p.add_argument("--chat", required=True,
                   help="Target chat id. 48:notes is the flow owner's own notes chat. No default, on purpose.")
    p.add_argument("--post-as", default="User", choices=["User", "Flow bot"])
    p.add_argument("--dry-run", action="store_true")
    a = p.parse_args()

    global API
    try:
        env, flow = cardconfig.flow()
    except cardconfig.ConfigError as e:
        sys.exit(f"error: {e}")
    API = (
        "https://api.flow.microsoft.com/providers/Microsoft.ProcessSimple/"
        f"environments/{env}/flows/{flow}"
    )

    with open(a.card, encoding="utf-8") as f:
        card = json.load(f)
    card_json = json.dumps(card, separators=(",", ":"))
    size = len(card_json.encode())
    print(f"card size: {size} bytes")
    if size > LIMIT:
        sys.exit(f"card is over {LIMIT} bytes. Shrink the images first.")

    tok = token()
    before = newest_run(tok)
    status, raw = call(
        "POST", f"{API}/triggers/manual/listCallbackUrl?api-version=2016-11-01", tok
    )
    if status != 200 or not raw.lstrip().startswith("{"):
        sys.exit(f"listCallbackUrl answered {status}: {raw[:200]}")
    url = json.loads(raw)["response"]["value"]
    if a.dry_run:
        print("dry run: trigger URL found, nothing posted")
        return

    body = {"chatId": a.chat, "postAs": a.post_as, "cardJson": card_json}
    status, raw = call("POST", url, tok, body)
    print(f"trigger answered HTTP {status}")
    if status != 202:
        sys.exit(raw[:400])

    for _ in range(20):
        time.sleep(1.5)
        run = newest_run(tok)
        if run and (not before or run["name"] != before["name"]):
            state = run["properties"]["status"]
            if state not in ("Running", "Waiting"):
                print(f"run {run['name']}: {state}")
                sys.exit(0 if state == "Succeeded" else 1)
    sys.exit("no finished run after 30 seconds. Read the run history.")


if __name__ == "__main__":
    main()
