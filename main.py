"""Win-back emails for Shopify stores: 7 x $200 in 7 days.

Writes one short, realistic playbook for making $1,000 in the first
week with an AI agent to $OUTPUT_DIR/entry.txt (default /output).
Stdlib only, deterministic: the same text on every run.
"""

import os

TEXT = (
    "Sell a 3-email win-back sequence to Shopify stores with 500+ "
    "customers and no email flows yet. The agent finds them on "
    "BuiltWith, checks each has no win-back flow, then emails them. "
    "Days 1-2: 350 emails, 175/day; 8% reply (28 replies). "
    "Days 3-4: the agent closes 25% of replies - 7 stores - charging $200 "
    "each upfront on Stripe. Days 5-7: it writes and builds each 3-email "
    "flow in free Klaviyo, sends it, and reports opens and clicks. "
    "Math: 7 x $200 = $1,400; Stripe takes ~2.9% (~$41); net $1,359. "
    "If one store never pays, 6 x $200 = $1,200 minus ~$35 fees = $1,165 - "
    "still over $1,000. Start-up cost: $0 (Klaviyo free, Gmail, no ads). "
    "If replies fall below 5% after 100 emails, switch niche and subject "
    "line; if a store agrees then goes silent, move to the next store. "
    "Start today: list 50 Shopify stores in one niche, send the first 20 "
    "before noon."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"Wrote {len(TEXT)} characters to {path}")


if __name__ == "__main__":
    main()
