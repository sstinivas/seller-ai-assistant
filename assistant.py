#!/usr/bin/env python3
"""Classify a buyer inquiry and draft a reply for human approval."""
import argparse, json, sys
from pathlib import Path

def classify(message: str) -> str:
    m = message.lower()
    if any(w in m for w in ("available", "still have", "in stock")):
        return "availability"
    if any(w in m for w in ("price", "discount", "cheaper", "nego", "best price")):
        return "price"
    if any(w in m for w in ("meet", "collect", "delivery", "ship")):
        return "meetup"
    if any(w in m for w in ("condition", "working", "fault", "defect")):
        return "condition"
    return "general"

def draft_reply(message: str, listing: dict) -> str:
    kind = classify(message)
    item, price = listing["item"], listing["price_sgd"]
    if kind == "availability":
        body = (f"Hi! Yes, the {item} is still available at S${price}."
                if listing.get("available") else f"Hi! Sorry, the {item} has been sold.")
    elif kind == "price":
        body = f"Hi! The listed price for the {item} is S${price}. Let me confirm the best I can do and get back to you."
    elif kind == "meetup":
        body = f"Hi! Meetup is at {listing['meetup']}. Let me know a time that works for you."
    elif kind == "condition":
        body = f"Hi! Condition: {listing['condition']}. Happy to send more photos if useful."
    else:
        body = f"Hi! Thanks for asking about the {item}. Let me check and reply properly shortly."
    return body + "\n\n[Draft only - review before sending]"

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("message")
    p.add_argument("--listing", type=Path, default=Path(__file__).with_name("listing.json"))
    args = p.parse_args(argv)
    listing = json.loads(args.listing.read_text())
    print(f"Category: {classify(args.message)}")
    print(draft_reply(args.message, listing))
    return 0

if __name__ == "__main__":
    sys.exit(main())
