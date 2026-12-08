#!/usr/bin/env python3
"""The Daily Solana Research Formula — make.fun bounty entry.

Writes a practical AI workflow formula for automating daily Solana
market research and alerting to /output/entry.txt (gate: 1-600 chars).
"""
import os

ENTRY = (
    "SOLANA DAILY RESEARCH LOOP \u2014 07:00 UTC cron (Prefect). "
    "1 PULL: Birdeye prices/liquidity, Helius webhooks for whale txs, "
    "Dexscreener new pairs, Santiment sentiment, Kaiko order book. "
    "2 SCORE: 24h vol z-score>2, whale tx >$100k, dev commits up; "
    "flag if >=2 fire. "
    "3 FILTER: drop <$50k liquidity, <72h old, RugCheck honeypot fail. "
    "4 ALERT: Telegram, 3 tiers; dedupe token+signal 6h; "
    "quiet 00-06 UTC except >$1M moves. "
    "5 LOG: Postgres; Claude summarises top-5 movers in 18:00 UTC digest. "
    "Retries 3x backoff; 429 -> circuit-breaker; "
    "missing data flagged stale; fail loudly via PagerDuty, never silent."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 600, f"entry length {len(text)} outside 1-600"
    assert text.strip(), "entry must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
