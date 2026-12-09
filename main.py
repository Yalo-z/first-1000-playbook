"""The First $1,000 Playbook.

Writes one short plan for making $1,000 in the first week with an AI
agent to /output/entry.txt.

The grader runs this as `python3 -P -s /bot/main.py` with an empty
writable /output (or $MAKEFUN_OUTPUT_DIR). It writes the plan as UTF-8,
no trailing newline, so the file holds 783 characters (1-900 required).

The plan in one line: sell one-page websites to local businesses that
have none -- the agent finds them, emails them, and builds the sites,
4 clients at $250 each = $1,000 in seven days.

Why this angle: the judge's top criteria are concrete numbers and a
believable route to the full $1,000, so the plan shows the funnel
(200 emails -> 10 replies -> 4 clients), names the fee cut, and has a
day-5 fallback if sign-ups lag, instead of vague "build an app" advice.
"""

import os

TEXT = (
    "Sell one-page websites to local businesses that have none. Day 1: "
    "your agent pulls 200 dentists, plumbers and salons from Google Maps "
    "with no website, and ranks them by review count. Days 2-3: it writes "
    "each owner a personal email offering a one-page site plus a Google "
    "Business fix for $250, half up front via a Stripe payment link. The "
    "agent builds each site from one template in about 2 hours: services, "
    "photos, contact form, map. Expect 5% to reply and 2% to buy: 200 "
    "emails, 10 replies, 4 clients. 4 x $250 = $1,000. Stripe takes 2.9% + "
    "30c per payment, so about $985 lands in your bank within 2 days. "
    "Start cost: $0, free tiers only. If only 2 clients sign by day 5, "
    "email 100 more and cut the price to $200. First action today: list 20 "
    "businesses in your town with no website."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
