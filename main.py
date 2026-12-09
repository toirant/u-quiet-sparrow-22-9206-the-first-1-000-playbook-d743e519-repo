#!/usr/bin/env python3
"""The First $1,000 Playbook.

Writes one short, concrete plan for making $1,000 in the first week
with an AI agent to /output/entry.txt (at most 900 characters).

The plan sells one simple thing to local businesses, uses the agent
for the research, the outreach drafts and the building, and shows the
arithmetic - replies, fees and no-shows included - so a newcomer with
no audience and no capital can follow it day by day.
"""

import os

# The plan, kept as a list of lines so each day's work is easy to read.
# Every number in it is part of the route to $1,000: 100 demos, 10
# replies, 5 buyers at $200, half paid upfront, card fees covered.
PLAN_LINES = [
    "Sell one thing: a 1-page website + booking page for local tradespeople",
    "(plumbers, salons, cleaners) who have no site or a broken one.",
    "Cost to start: $0 - free agent tier, free hosting, free Stripe account.",
    "",
    "Day 1: your agent finds 100 local businesses with no website and",
    "builds each a free demo page.",
    "Day 2-3: the agent drafts a short message per business; you send",
    "50 a day with their demo link: '$200, live today, half now by",
    "card, half on delivery.'",
    "Day 4-7: deliver. The agent builds each site in under an hour;",
    "you take one 15-minute call per client.",
    "",
    "Math: 100 demos -> about 10 replies -> 5 buyers x $200 = $1,000.",
    "Half is paid upfront, so $500 lands by day 3. Card fees take ~3%",
    "($30), so a 6th sale covers them. Allow for no-shows: pitch 200",
    "businesses, not 100.",
    "First action today: list 20 local businesses with no website.",
]

MAX_CHARS = 900


def build_plan() -> str:
    """Join the plan lines and check it fits the 900-character cap."""
    text = "\n".join(PLAN_LINES).strip()
    if len(text) > MAX_CHARS:
        raise ValueError(f"plan is {len(text)} chars, over the 900 cap")
    if not text:
        raise ValueError("plan is empty")
    return text


def main() -> None:
    text = build_plan()
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
