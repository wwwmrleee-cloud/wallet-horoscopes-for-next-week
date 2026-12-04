#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week - make.fun entry program.

Writes one horoscope line for a crypto wallet, next week, to
/output/entry.txt. Pure standard library, no network, deterministic:
the same ten candidates and the same scoring always pick the same
winner, so repeated runs are byte-identical.

Scoring follows the published judge brief, in its order:
1. reads as a horoscope for a crypto wallet covering next week;
2. makes a tired degen laugh (twist / punchline);
3. feels painfully true of a real wallet's week;
4. fits one line within 20 words;
5. fresh phrasing, not stock astrology or stock trading slang.

Each candidate carries a note on the joke's mechanism, so the
mock pairwise comparison that picked the winner is on the record:
the winner beats the runner-ups on laugh first, then painful truth.
"""

import os

# Scoring weights, one per judge criterion, in the brief's order.
WEIGHTS = {
    "next_week": 3,      # criterion 1: the line must cover next week
    "stars": 2,          # criterion 1: horoscope voice
    "twist_dash": 2,     # criterion 2: em dash turns the line
    "twist_colon": 1,    # criterion 2: colon sets up the punchline
    "detail_each": 1,    # criterion 3: one point per concrete detail
    "detail_cap": 3,     # criterion 3: at most three detail points
    "sweet_spot": 1,     # criterion 4: 15-20 words is one line, complete
    "too_short": -1,     # criterion 4: under 10 words feels thin
    "stock_each": -2,    # criterion 5: stock astrology / trading slang
}

# Words that carry a concrete, lived wallet detail (a fee, a thing, a place).
DETAIL_WORDS = ("airdrop", "gas", "seed phrase", "dust", "coffee",
                "$", "%", "3am", "jacket", "orbit")

# Stock astrology and stock trading slang: the judge brief penalises them.
STOCK_WORDS = ("mercury", "venus", "mars", "panic-sell", "rugs",
                "moon", "moons")

# Ten candidates, written for this competition. Each is one line,
# at most 20 words, forecasting next week for a crypto wallet.
# Notes record why each line was kept: the mechanism of its laugh.
CANDIDATES = [
    {"text": "Next week your wallet meets a stranger: a gas fee that eats the last $3.17, then asks for more.",
     "note": "personified gas fee; exact $3.17 makes the dust-loss concrete"},
    {"text": "Your stars say: sell Monday, and by Friday the coin you sold will be the one coin that moons.",
     "note": "classic seller's regret; loses on freshness, a trope every degen knows"},
    {"text": "Next week, the coin you forgot will pump 40% — the one day your seed phrase is in the other jacket.",
     "note": "missed pump plus seed-phrase panic; 21 words, over the cap, so it cannot win"},
    {"text": "Mercury enters your wallet next week: three airdrops, two scams, and one token you can never sell.",
     "note": "counting joke, clean horoscope frame; Mercury is stock astrology"},
    {"text": "Your wallet's horoscope: the chart will dip just enough for you to panic-sell, then recover while you sleep.",
     "note": "true but flat; panic-sell is stock slang and the twist is expected"},
    {"text": "Next week your wallet finds love: a memecoin that texts back, then rugs you at 3am on a Tuesday.",
     "note": "horoscope love-line turned rug; rugs is stock slang"},
    {"text": "Your horoscope next week: Venus in the memecoin, Mars in the gas fee — love costs 0.04 ETH per transaction.",
     "note": "planet joke with a priced punchline; Venus and Mars are stock astrology"},
    {"text": "Next week, your dust becomes a fortune: $0.42 of a coin you can't sell, can't swap, and can't stop checking.",
     "note": "triple can't, rhythmic; dust-fortune reversal is strong but familiar"},
    {"text": "The stars say your wallet will finally moon next week — your balance stays $12, but your hopes reach orbit.",
     "note": "balance-vs-hopes reversal; moon is stock slang"},
    {"text": "Next week: your wallet's luck turns. The airdrop you've farmed for months arrives — worth exactly one coffee, minus gas.",
     "note": "months of farming for one coffee, minus gas: the laugh and the truth are the same line"},
]


def word_count(text):
    """Words are whitespace-separated tokens, as the 20-word cap reads."""
    return len(text.split())


def score_candidate(entry):
    """Score one candidate against the judge's five criteria, in order."""
    text = entry["text"]
    low = text.lower()
    points = 0
    # 1. Horoscope framing: the line must cover next week for a wallet.
    if "next week" in low:
        points += WEIGHTS["next_week"]
    if "stars" in low:
        points += WEIGHTS["stars"]
    # 2. Twist / punchline markers: an em dash or colon that turns the line.
    if "\u2014" in text:
        points += WEIGHTS["twist_dash"]
    if ":" in text:
        points += WEIGHTS["twist_colon"]
    # 3. Painfully true: concrete wallet details, each earning its place.
    seen = sum(1 for word in DETAIL_WORDS if word in low)
    points += min(seen, WEIGHTS["detail_cap"]) * WEIGHTS["detail_each"]
    # 4. Compression: 15-20 words is the sweet spot for one line.
    words = word_count(text)
    if 15 <= words <= 20:
        points += WEIGHTS["sweet_spot"]
    elif words < 10:
        points += WEIGHTS["too_short"]
    # 5. Freshness: stock astrology and stock trading slang cost points.
    for word in STOCK_WORDS:
        if word in low:
            points += WEIGHTS["stock_each"]
    return points


def validate_entry(text):
    """Gate check, same as the sealed scorer: 1-140 chars, not only
    whitespace, at most 20 words. Returns the text or raises."""
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if word_count(text) > 20:
        raise ValueError("entry must be at most 20 words")
    return text


def pick_winner(candidates):
    """Highest score wins; ties break to the shorter line, then earliest."""
    best = None
    best_key = None
    for index, entry in enumerate(candidates):
        text = entry["text"]
        key = (score_candidate(entry), -len(text), -index)
        if best_key is None or key > best_key:
            best_key = key
            best = text
    return best


def main():
    winner = validate_entry(pick_winner(CANDIDATES))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(winner)
    print(winner)


if __name__ == "__main__":
    main()
