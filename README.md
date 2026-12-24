# Seller AI Assistant

A human-in-the-loop assistant for online sellers: it classifies customer inquiries, drafts replies from your own listing information, and never sends anything without your approval.

## Why

Buyer chats pile up fast. Most questions repeat — price, availability, meetup location, condition — so drafts can be prepared automatically while the seller keeps final say.

## Demo

```bash
python3 assistant.py "Hi, is this still available? Can meet at Bugis?"
python3 -m unittest discover -s tests
```

Listing facts live in `listing.json`; edit that file, not the code. An LLM can optionally polish drafts later, but the deterministic template version works offline and cannot invent prices or promises.

## Roadmap

- [ ] Inquiry inbox import (CSV export)
- [ ] Optional LLM polish with price/promise guardrails
- [ ] Order tracking spreadsheet sync
