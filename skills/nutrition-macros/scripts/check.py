"""Reconcile supplied macro quantities against an energy figure."""
import argparse
import json
from math import isfinite


def quantity(value):
    x = float(value)
    if not isfinite(x) or x < 0:
        raise argparse.ArgumentTypeError("Expected a finite nonnegative number")
    return x


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("kcal", "protein", "fat", "carbs"):
        parser.add_argument("--" + name, type=quantity, required=name != "carbs")
    args = parser.parse_args()
    if not args.kcal:
        parser.error("Provide positive kcal")
    base = args.protein * 4 + args.fat * 9
    if args.carbs is None:
        if base > args.kcal:
            parser.error("Protein and fat alone exceed the stated energy. Verify the entries.")
        result = {"residual_carbs_g": round((args.kcal - base) / 4, 3)}
    else:
        total = base + 4 * args.carbs
        if not isfinite(total):
            parser.error("Energy is outside the numerical range")
        result = {"estimated_kcal": round(total, 3), "difference_kcal": round(total - args.kcal, 3)}
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
