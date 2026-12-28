#!/usr/bin/env python3
"""costperwear - cost per wear for buy-it-for-life clothing decisions.

A durable jacket at $300 that survives 500 wears beats a $60 jacket that
dies at 80 wears only if the math agrees. This tool does the math:
price per wear, with optional care cost per wear (washing, repairing,
re-waterproofing) folded in, and a compare mode for two candidates.

Standard library only. One file. No dependencies, offline.

Doctests:

>>> round(cost_per_wear(300, 500), 4)
0.6
>>> round(cost_per_wear(60, 80), 4)
0.75
>>> round(effective_per_wear(300, 500, 0.10), 4)
0.7
>>> round(effective_per_wear(60, 80, 0.25), 4)
1.0
>>> compare((300, 500, 0.10), (60, 80, 0.25))['winner']
'durable'
>>> compare((300, 500, 0.10), (60, 80, 0.25))['durable']['per_wear']
0.7
"""

import argparse
import json
import sys


def cost_per_wear(price: float, wears: int) -> float:
    """Raw purchase price divided by expected wears."""
    if price < 0:
        raise ValueError("price cannot be negative")
    if wears <= 0:
        raise ValueError("wears must be at least 1")
    return price / wears


def effective_per_wear(price: float, wears: int, care_per_wear: float = 0.0) -> float:
    """Per-wear cost including washing, repairs, re-proofing, and so on."""
    if care_per_wear < 0:
        raise ValueError("care cost cannot be negative")
    return cost_per_wear(price, wears) + care_per_wear


def compare(a: tuple, b: tuple) -> dict:
    """Score two (price, wears, care_per_wear) candidates."""
    pa, ea = dict(zip(("price", "wears", "care"), a)), None
    durable = {
        "per_wear": round(effective_per_wear(*a), 4),
        "price": a[0], "wears": a[1], "care_per_wear": a[2],
    }
    cheap = {
        "per_wear": round(effective_per_wear(*b), 4),
        "price": b[0], "wears": b[1], "care_per_wear": b[2],
    }
    winner = "durable" if durable["per_wear"] <= cheap["per_wear"] else "cheap"
    return {"durable": durable, "cheap": cheap, "winner": winner}


def main() -> int:
    p = argparse.ArgumentParser(
        description="Cost per wear for buy-it-for-life clothing math.")
    p.add_argument("price", type=float, help="purchase price of the item")
    p.add_argument("wears", type=int, help="expected wears over the item's life")
    p.add_argument("--care", type=float, default=0.0,
                   help="care cost per wear (washing, repairs, re-proofing)")
    p.add_argument("--vs", nargs=3, metavar=("P2", "W2", "C2"),
                   help="compare against a second price wears care candidate")
    p.add_argument("--json", action="store_true", help="emit JSON")
    args = p.parse_args()

    try:
        base = effective_per_wear(args.price, args.wears, args.care)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.vs:
        try:
            second = (args.price, args.wears, args.care)
            third = (float(args.vs[0]), int(args.vs[1]), float(args.vs[2]))
            result = compare(second, third)
        except (ValueError, IndexError) as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 2
        if args.json:
            print(json.dumps(result, indent=2))
        else:
            print(f"candidate A: ${result['durable']['per_wear']:.2f}/wear "
                  f"(${result['durable']['price']:.0f} over {result['durable']['wears']} wears)")
            print(f"candidate B: ${result['cheap']['per_wear']:.2f}/wear "
                  f"(${result['cheap']['price']:.0f} over {result['cheap']['wears']} wears)")
            print(f"winner:  {result['winner']}")
        return 0

    if args.json:
        print(json.dumps({"per_wear": round(base, 4), "price": args.price,
                          "wears": args.wears, "care_per_wear": args.care}))
    else:
        print(f"${base:.2f} per wear over {args.wears} wears")
    return 0


if __name__ == "__main__":
    sys.exit(main())
