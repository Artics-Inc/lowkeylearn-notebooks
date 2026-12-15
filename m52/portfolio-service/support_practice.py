"""Synthetic data for the FAQ matcher and demand forecaster projects.

Run `python datasets/generators/practice.py` to rewrite the CSV and JSON files in datasets/portfolio/.
Graders keep a copy of this file as support_practice.py (tests/test_curriculum.py checks the copies match) and
generate FRESH data from other seeds, so a solution that memorised the shipped files won't pass.
"""
from __future__ import annotations

import json
import math
import random
from pathlib import Path

# ------------------------------------------------------------------ FAQ matcher
FAQ = [
    {"id": "refund-time", "question": "How long does a refund take to reach my card?", "answer": "Refunds reach your card within 5 business days of us receiving the bike."},
    {"id": "return-window", "question": "How many days do I have to return a bike?", "answer": "You can return any bike within 30 days of delivery."},
    {"id": "ship-canada", "question": "Do you ship to Canada?", "answer": "Yes, we ship to the US and Canada."},
    {"id": "free-shipping", "question": "Is shipping free?", "answer": "Shipping is free on orders over 500 dollars."},
    {"id": "frame-warranty", "question": "Is the frame covered by a warranty?", "answer": "Every frame has a lifetime warranty."},
    {"id": "parts-warranty", "question": "How long are parts and components covered?", "answer": "Parts are covered for 2 years against defects."},
    {"id": "assembly-time", "question": "How long does assembly take?", "answer": "About 10 minutes with the included tool."},
    {"id": "size-guide", "question": "Which frame size should I choose for my height?", "answer": "Use the size chart: under 165 cm small, 165 to 180 cm medium, over 180 cm large."},
    {"id": "track-order", "question": "How do I track my order?", "answer": "Use the tracking link in your shipping email."},
    {"id": "change-address", "question": "Can I change my delivery address after ordering?", "answer": "Yes, within 24 hours of ordering, from your account page."},
    {"id": "payment-methods", "question": "Which payment methods do you accept?", "answer": "Cards, PayPal and bank transfer."},
    {"id": "test-ride", "question": "Can I book a test ride in a store?", "answer": "Yes, book a free test ride at any of our stores online."},
]

# Each intent's user phrasings are built from a few interchangeable pieces, so fresh seeds give new wordings.
_PIECES = {
    "refund-time": (["how long until", "when will", "how many days before", "how soon will"], ["my refund", "the refund", "my money", "the refund money"], ["reach my card", "arrive", "get back to my card", "show up on my card", "come back"]),
    "return-window": (["how many days do i have to", "until when can i", "what is the time limit to", "how long can i wait to"], ["return", "send back", "return my", "send back my"], ["a bike", "the bike", "my bicycle", "an unwanted bike"]),
    "ship-canada": (["do you", "can you", "is it possible to", "will you"], ["ship", "deliver", "send bikes", "ship orders"], ["to canada", "to toronto in canada", "to vancouver canada", "outside the us to canada"]),
    "free-shipping": (["is", "do i pay for", "how much is", "are there costs for"], ["shipping", "delivery shipping", "the shipping fee", "shipping costs"], ["free", "on big orders", "for my order", "on orders over 500"]),
    "frame-warranty": (["is the", "does the warranty cover the", "what if the", "is there a warranty on the"], ["frame", "bike frame", "aluminium frame", "carbon frame"], ["covered by warranty", "if it cracks", "warranty", "for life"]),
    "parts-warranty": (["how long are", "are the", "what warranty do", "is there cover for"], ["parts", "components", "gears and parts", "brakes and components"], ["covered", "under warranty", "protected against defects", "covered for defects"]),
    "assembly-time": (["how long does", "how much time does", "is it quick to do", "how many minutes for"], ["assembly", "the assembly", "assembling the bike", "bike assembly"], ["take", "need", "usually take", "with the tool"]),
    "size-guide": (["which", "what", "how do i pick the right", "help me choose a"], ["frame size", "bike size", "size", "frame size chart"], ["for my height", "should i choose", "for 175 cm", "fits me"]),
    "track-order": (["how do i", "where can i", "is there a way to", "can i"], ["track", "follow", "see tracking for", "check tracking of"], ["my order", "my delivery", "the order", "my package order"]),
    "change-address": (["can i change", "how do i update", "is it possible to edit", "i need to fix"], ["my delivery address", "the address", "my shipping address", "the delivery address"], ["after ordering", "on my order", "after i ordered", "for my order"]),
    "payment-methods": (["which", "what", "do you take", "can i use"], ["payment methods", "ways to pay", "paypal payment", "card payment methods"], ["do you accept", "are accepted", "at checkout", "for payment"]),
    "test-ride": (["can i book", "how do i get", "is there a", "where can i arrange"], ["a test ride", "a free test ride", "test rides", "a ride test"], ["in a store", "at a store", "near me in store", "before buying"]),
}
_OFF_TOPIC = ["what is the weather tomorrow", "tell me a joke about cats", "who won the football game", "what is the capital of peru",
              "recommend a good pizza place", "how do i bake sourdough bread", "translate hello into japanese", "what time is it in tokyo",
              "write a poem about the sea", "is the stock market up today", "how tall is mount everest", "best movie of all time"]


def faq_questions(seed: int, per_intent: int = 6, off_topic: int = 12) -> list[dict]:
    """User questions labelled with the FAQ id they match, or None for off-topic ones."""
    rng = random.Random(seed)
    rows, seen = [], set()
    for intent, (a, b, c) in _PIECES.items():
        made, tries = 0, 0
        while made < per_intent and tries < 200:
            tries += 1
            text = f"{rng.choice(a)} {rng.choice(b)} {rng.choice(c)}?"
            if text not in seen:
                seen.add(text); rows.append({"text": text, "faq_id": intent}); made += 1
    for text in rng.sample(_OFF_TOPIC, min(off_topic, len(_OFF_TOPIC))):
        rows.append({"text": text + "?", "faq_id": None})
    rng.shuffle(rows)
    return rows


# ------------------------------------------------------------------ demand forecaster
def demand(seed: int, months: int = 96) -> list[dict]:
    """Monthly bike-share riders (thousands): growth, a summer peak, a December dip, noise, and one strike month."""
    rng = random.Random(seed)
    base, growth = rng.uniform(80, 120), rng.uniform(0.6, 1.4)
    amp = rng.uniform(25, 40)
    strike = rng.randrange(24, months - 24)
    rows = []
    for t in range(months):
        month = t % 12
        season = amp * math.sin(2 * math.pi * (month - 3) / 12) - (12 if month == 11 else 0)
        y = base + growth * t + season + rng.gauss(0, 4)
        if t == strike:
            y *= 0.55
        rows.append({"month": f"{2018 + t // 12}-{month + 1:02d}", "riders": round(y, 2)})
    return rows


# ------------------------------------------------------------------ LoRA sentiment tuner
_REVIEW_WORDS = {
    "product": {
        1: ["sturdy", "reliable", "fast delivery", "great battery", "works perfectly", "excellent build", "worth the price", "easy setup"],
        0: ["broken", "flimsy", "battery died", "stopped working", "cheap plastic", "late delivery", "missing parts", "overpriced"],
        "filler": ["the charger", "this blender", "my order", "the packaging", "the cable", "this lamp", "the box", "the seller"],
    },
    "movie": {
        1: ["masterpiece", "brilliant acting", "gripping plot", "moving soundtrack", "stunning visuals", "loved every scene", "superb cast", "clever script"],
        0: ["boring", "wooden acting", "predictable plot", "dull dialogue", "far too long", "terrible ending", "weak script", "fell asleep"],
        "filler": ["the director", "this film", "the sequel", "the cinema", "the trailer", "this movie", "the story", "the actors"],
    },
}


def reviews(domain: str, seed: int, n: int = 200) -> list[dict]:
    """Short labelled reviews (label 1 positive, 0 negative) from the 'product' or 'movie' domain."""
    rng = random.Random(f"{domain}-{seed}")
    words = _REVIEW_WORDS[domain]
    rows = []
    for _ in range(n):
        label = rng.randint(0, 1)
        parts = rng.sample(words[label], 2) + [rng.choice(words["filler"])]
        if rng.random() < 0.3:
            parts.append(rng.choice(words[1 - label]))  # mixed feelings: one phrase from the other side
        rng.shuffle(parts)
        rows.append({"text": " ".join(parts), "label": label})
    return rows


def base_model(dim: int = 128, hidden: int = 64, steps: int = 600):
    """The frozen 'pre-trained' network, trained on product reviews: features x -> h = tanh(H x + c) -> logits = V h + d.
    Returns (embed, params): embed(texts) -> features; params = {"H": hidden x dim, "c", "V": 2 x hidden, "d"}."""
    import numpy as np
    from lowkey_llm import Embedder

    emb = Embedder(dim=dim)

    def embed(texts):
        return np.array([emb.embed(t) for t in texts])

    data = reviews("product", 0, 400)
    X, y = embed([r["text"] for r in data]), np.array([r["label"] for r in data])
    rng = np.random.default_rng(0)
    H, c = rng.normal(0, 0.3, (hidden, dim)), np.zeros(hidden)
    V, d = rng.normal(0, 0.3, (2, hidden)), np.zeros(2)
    for _ in range(steps):
        h = np.tanh(X @ H.T + c)
        z = h @ V.T + d
        p = np.exp(z - z.max(axis=1, keepdims=True)); p /= p.sum(axis=1, keepdims=True)
        p[np.arange(len(y)), y] -= 1
        p /= len(y)
        dh = (p @ V) * (1 - h ** 2)
        V -= 1.0 * p.T @ h; d -= 1.0 * p.sum(axis=0)
        H -= 1.0 * dh.T @ X; c -= 1.0 * dh.sum(axis=0)
    return embed, {"H": H, "c": c, "V": V, "d": d}

# ------------------------------------------------------------------ model service (moderation)
_MSG = {
    0: ["thanks for the quick reply", "when does the store open", "my bike arrived today", "love the new colour",
        "can you help me with sizing", "the delivery was on time", "great tips in the forum", "which tyres do you recommend",
        "see you at the group ride", "how do i adjust the brakes"],
    1: ["buy cheap followers now", "click this link to win money", "you are an idiot", "free crypto giveaway today",
        "send me your password", "this is a scam call me", "worst idiots ever shut up", "limited offer win a prize now",
        "visit my site for cheap pills", "i will report you idiot"],
}
CHANNELS = ("chat", "forum", "email")


def messages(seed: int, n: int = 300, long_share: float = 0.0) -> list[dict]:
    """Labelled community messages: label 1 needs moderation (spam or abuse), 0 is fine.
    long_share > 0 makes that share of messages much longer (a drift scenario: a new long-post feature)."""
    rng = random.Random(f"msg-{seed}")
    rows = []
    for _ in range(n):
        label = 1 if rng.random() < 0.3 else 0
        parts = [rng.choice(_MSG[label])]
        if rng.random() < 0.5:
            parts.append(rng.choice(_MSG[0]))
        if rng.random() < long_share:
            parts += [rng.choice(_MSG[0]) for _ in range(rng.randint(6, 12))]
        rng.shuffle(parts)
        rows.append({"text": " ".join(parts), "channel": rng.choice(CHANNELS), "label": label})
    return rows


def main() -> None:
    out = Path(__file__).resolve().parents[1] / "portfolio"
    out.mkdir(exist_ok=True)
    (out / "faq.json").write_text(json.dumps(FAQ, indent=2) + "\n")
    with open(out / "faq_questions.csv", "w") as f:
        f.write("text,faq_id\n")
        for r in faq_questions(11):
            f.write(f"\"{r['text']}\",{r['faq_id'] or ''}\n")
    with open(out / "demand.csv", "w") as f:
        f.write("month,riders\n")
        for r in demand(21):
            f.write(f"{r['month']},{r['riders']}\n")
    print("wrote faq.json, faq_questions.csv and demand.csv to", out)


if __name__ == "__main__":
    main()
