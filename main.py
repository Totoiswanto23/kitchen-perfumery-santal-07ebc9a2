"""Kitchen Perfumery: The Inspired-by Santal 33 Formula.

Writes a concise DIY sandalwood-led fragrance formula (grams by note,
dilution, maceration, patch-test safety) to /output/entry.txt.

Run: python3 main.py
"""

import os

FORMULA = """SANTAL AT HOME — inspired by Santal 33 (not a copy). Concentrate 10.00 g, 0.01 g scale.
TOP: cardamom EO 0.30 g, bergamot FCF 0.20 g, violet leaf absolute 0.05 g.
HEART: Hedione 1.50 g, beta-ionone (violet-iris) 0.50 g, linalool 0.20 g.
BASE: Sandalore 2.20 g, sandalwood EO 0.80 g, Ebanol 0.70 g, cedarwood Virginia 1.10 g, Iso E Super 1.40 g, Ambroxan 0.35 g, ethylene brassylate 0.45 g, leather accord (IFRA-compliant) 0.15 g, cypriol 0.10 g.
Sandalwood = 37%: dry, creamy wood leads; cedar/Iso E = pencil-shaving edge, cardamom-violet = green sparkle.
MIX base, heart, then top in amber glass; swirl, rest 48 h.
DILUTE 16%: 1.60 g concentrate + 8.40 g perfumer's ethanol (190 proof) = 10 g EDP.
MACERATE cool/dark 3 weeks; shake daily week 1, then weekly. If cloudy, chill 2 h, coffee-filter, rest 48 h.
SAFETY: violet leaf, leather, cypriol each <0.25% of finished spray; check suppliers' IFRA Cat. 4 limits. Patch-test inside elbow 24-48 h; stop if itching/redness. Avoid eyes/broken skin."""


def main() -> None:
    if not (1 <= len(FORMULA) <= 1000) or not FORMULA.strip():
        raise SystemExit(f"formula is {len(FORMULA)} characters, outside the 1-1000 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(FORMULA)
    print(f"wrote {path} ({len(FORMULA)} characters)")


if __name__ == "__main__":
    main()
