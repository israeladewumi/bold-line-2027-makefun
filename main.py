"""Entry for the make.fun bounty 'One Bold Line: Crypto and AI'.

The program writes one bold prediction for crypto and AI in 2027
to entry.txt in the output directory. The text is fixed, so every
run produces byte-identical output. Market figures were fetched
on 8 December 2026 at about 02:05Z: BTC $46,967, down 46.89%
year to date after an early-December crash toward $41,000;
stablecoin supply near $277.67bn on 1 Dec after passing $300bn
in May 2026; Coinbase x402 past 160 million transactions by
mid-2026, mostly USDC on Base and Solana. Spot Bitcoin ETFs
lost $4.18bn over ten straight outflow days into early
December, while listed miners announced over $70bn in AI and
HPC contracts, so the call bets on agent settlement volume
rather than on a price recovery.
"""

import os

ENTRY_PARTS = [
    "In 2027, AI agents will pay each other over one billion ",
    "times in USDC on Base and Solana, settling at least ",
    "$1 billion in a single month with no human approving ",
    "each payment.",
]

ENTRY = "".join(ENTRY_PARTS)

MAX_CHARACTERS = 200

REQUIRED_FRAGMENTS = [
    "In 2027, AI agents will pay each other",
    "over one billion times in USDC",
    "on Base and Solana",
    "at least $1 billion in a single month",
    "no human approving each payment.",
]


def validate(text):
    """Check the entry against the gate before writing it out.

    The gate wants UTF-8 text of 1 to 200 characters that is not
    only whitespace. The judge brief also wants one sharp 2027
    prediction committing to a concrete mechanism, so the single
    line, the one-billion count, the $1 billion month and the
    human-free settlement are checked here too.
    """
    if len(text) > MAX_CHARACTERS:
        raise ValueError("entry exceeds the character cap")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must stay on one line")
    if not text.startswith("In 2027,"):
        raise ValueError("entry must open as a 2027 prediction")
    if text.count(".") != 1:
        raise ValueError("entry must land as one sharp statement")
    for fragment in REQUIRED_FRAGMENTS:
        if fragment not in text:
            raise ValueError("entry is missing: " + fragment)
    if not text.endswith("each payment."):
        raise ValueError("entry must close on the human-free payment")
    return text


def main():
    text = validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
