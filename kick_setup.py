#!/usr/bin/env python3
"""
Garland Kick Chatbot — live setup checker (dry-run)
================================================
Checks the buyer's own Kick setup and shows what the bot
WOULD do, without connecting to Kick at all.

Environment variables (never put a real key/token in code):
  KICK_API_KEY, KICK_CHANNEL

Run it:
  python3 kick_setup.py --dry-run
  python3 kick_setup.py --dry-run --no-welcome

What it does NOT do:
  - It does NOT include an account, API key, or token. The buyer
    supplies their own — see README.md.
  - It never prints, logs, or sends the key/token anywhere.
    --dry-run shows it masked only.
  - It does NOT connect to Kick in dry-run mode. A live
    connection needs the buyer to follow the README steps and
    use Kick API / Kick chat (check Kick's current developer docs), with their own account, and follow
    Kick's rules. No guarantee of uptime or results.
"""

import argparse
import os
import sys

import chatbot

VERSION = "1.3.2"

DRY_RUN_EXAMPLES = [
    ("WaveRider", "hi everyone!"),
    ("CoolumFan", "!hello"),
    ("SunnySide", "feeling really sad today"),
    ("NoosaNina", "!shoutout CoolumCoastWalks"),
    ("GoldCoastGamer", "!raid ByronBayBen"),
    ("SpammySam", "BUY FOLLOWERS AT FREESCAM DOT COM"),
]


def mask(value):
    if not value:
        return "(not set)"
    return "(set, length %d)" % len(value)


def main():
    parser = argparse.ArgumentParser(
        description="Garland Kick Chatbot — check live setup (dry-run only).")
    parser.add_argument("--version", action="version", version="%(prog)s 1.3.2")
    parser.add_argument("--dry-run", action="store_true",
                        help="Check setup and show example replies, without connecting")
    parser.add_argument("--no-welcome", action="store_true",
                        help="Do not welcome new chatters when they join")
    parser.add_argument("--config", default="config.json",
                        help="Optional JSON config file (default: config.json if present)")
    args = parser.parse_args()

    config = chatbot.load_config(args.config)
    print("Garland Kick Chatbot — setup check (dry run).")
    print("Nothing is sent anywhere. No key/token is printed.\n")
    for name in "KICK_API_KEY, KICK_CHANNEL".split(", "):
        print(f"  {name}: {mask(os.environ.get(name, ''))}")
    print(f"  Welcome on join: {'no' if args.no_welcome else 'yes'}")
    print(f"  Connects via: Kick API / Kick chat (check Kick's current developer docs)")
    print()
    print("Example replies to sample chat (same logic as --demo):")
    for user, text in DRY_RUN_EXAMPLES:
        flags = chatbot.moderate({"text": text}, config)
        reply = chatbot.get_reply(text, config)
        print(f"  [{user}] {text}")
        if flags:
            print(f"    [MOD] Flagged — {'; '.join(flags)} (log only, no action)")
        if reply:
            print(f"    [{config['bot_name']}] -> {reply}")
        else:
            print("    (no reply)")
    print()
    print("To go live, follow the steps in README.md — set the")
    print("environment variables above, then connect with")
    print(f"  Kick API / Kick chat (check Kick's current developer docs)")
    print("Test in your own channel/server first, with !hello.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
