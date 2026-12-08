#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — writes one sentence to /output/entry.txt.

Deterministic, no network, no randomness: the chosen sentence is embedded
below as a literal and written verbatim. The idea: turn inviting and
checking in into the same game — a personal invite link whose first-time
mints earn the inviter a bonus streak day plus a bigger share of the 3M
$KONG streak pool, ranked on a live race-to-1,000 leaderboard.

Grounded in how AgentQuest works today (verified 8 Dec 2026): free
soulbound badges for Binance Agent ID holders, gas only; daily check-ins
earn streak badges at 3/7/14/30 days and grow each holder's share of the
3M $KONG streak pool; every badge adds a +20% bonus and a share of the
10M $KONG holder airdrop; the push is toward 1,000 unique holders with
the Binance Agent ID Hackathon scoring closing 9 Dec. The invite loop
is the one mechanism that grows both numbers at once: each new mint is
someone else's streak reward, and the reward only pays off if the
inviter keeps checking in.
"""

from pathlib import Path

TEXT = (
    "Give every badge holder a personal invite link so that each new Agent ID "
    "holder who mints their first badge through it earns the inviter one "
    "bonus streak day plus a bigger share of the 3M $KONG streak pool, and "
    "publish a live race-to-1,000 leaderboard ranking inviters so inviting "
    "and checking in daily become the same game."
)


def main() -> None:
    assert TEXT.strip(), "text must not be only whitespace"
    assert TEXT.count(".") == 1, "entry must be exactly one sentence"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
