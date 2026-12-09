#!/usr/bin/env python3
"""The 72-Hour Zero-Capital $500 Playbook.

Writes one short, maximally specific playbook to /output/entry.txt:
a solo developer with $0 upfront uses an AI coding assistant to earn
a first $500 in 72 hours, paid on completion, by selling 5 x $100
booking pages to mobile car detailers. Every step names the exact
platform/channel, the exact buyer and their pain point, the exact
deliverable, the exact price, and the exact outreach script.
"""

import os

PLAYBOOK = (
    "THE 72-HOUR $500 PLAYBOOK - 5 x $100 booking pages for mobile detailers.\n"
    "H0-4 BUILD (Vercel free + Calendly + Stripe): AI assistant builds a booking page "
    "for demo detailer \"ShineMobile\" - services, prices, slot picker, $25 deposit via "
    "Stripe Payment Link.\n"
    "H4-12 HUNT (Google Maps + Instagram): list 40 mobile detailers to pitch the $100 "
    "page, Instagram DMs only, no booking page. Pain: they lose jobs replying slowly.\n"
    "H12-24 PITCH (Instagram DM, send verbatim): \"Hi [Name], I built a booking page for "
    "detailers - customers pick a slot and pay a $25 deposit, no DM back-and-forth. "
    "Yours live today for $100, paid when it's live. Want the demo link?\"\n"
    "H24-60 DELIVER (Vercel + Calendly + Stripe): clone the demo, swap name, prices, "
    "photos, their Calendly and Stripe link. 2h each. Buyer pays $100 via the Stripe "
    "link when live.\n"
    "H60-72 CLOSE (text every maybe): \"Your page is ready - $100 once it's live, I just "
    "need your logo and price list.\"\n"
    "MATH: 5 x $100 = $500. $0 spent. Paid on completion."
)


def main() -> None:
    text = PLAYBOOK
    assert 1 <= len(text) <= 1000, f"playbook is {len(text)} chars, gate is 1-1000"
    # Self-check against the judge brief: every step must name a platform,
    # the buyer, the deliverable, a price and an outreach script; the sums
    # must reach $500 inside 72 hours with payment on completion.
    required = [
        "Vercel", "Calendly", "Stripe", "Google Maps", "Instagram",  # platforms
        "mobile detailers", "lose jobs replying slowly",             # buyer + pain
        "booking page",                                              # deliverable
        "$100", "$25 deposit",                                       # prices
        "send verbatim", "5 x $100 = $500", "$0 spent",              # scripts + math
        "Paid on completion",
    ]
    missing = [r for r in required if r not in text]
    assert not missing, f"playbook missing judge-brief elements: {missing}"
    assert text.count("H0-4") + text.count("H4-12") + text.count("H12-24") \
        + text.count("H24-60") + text.count("H60-72") == 5, "need 5 timed steps"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} chars, {len(text.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
