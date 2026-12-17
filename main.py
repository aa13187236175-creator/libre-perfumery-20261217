import os

TEXT = """Libre-inspired, one 30 g bottle (original blend):
Perfumer's alcohol 21.00 g; lavender oil 1.20 g; mandarin oil 0.90 g;
blackcurrant bud absolute 0.30 g; petitgrain oil 0.50 g; orange blossom
absolute 0.60 g; jasmine absolute 0.40 g; vanilla absolute 0.50 g;
cedarwood oil 0.40 g; ambroxan (ambergris-style) 0.20 g; musk 0.40 g;
water 3.60 g.
Mix on a 0.01 g scale in glass: dissolve ambroxan, musk, vanilla and
cedar in the alcohol, add florals, then citrus and lavender; stir, add
water last, bottle.
Macerate 2-3 weeks in the dark, shaking daily; rest 48 hours, decant
off any sediment. Judge it 10 minutes after spraying, once the
lavender-citrus opening settles into the warm base.
Safety: patch-test on the inner elbow, wait 24 hours before wearing;
keep from flames and broken skin."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
