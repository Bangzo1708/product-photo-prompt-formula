import os

TEXT = """FORMULA: (swap PRODUCT) Studio e-commerce photo of [PRODUCT: ___], single centered hero, 70% of square frame, [BACKGROUND: seamless warm-white sweep], [LIGHTING: large softbox upper-left, white fill right, soft shadow], [CAMERA ANGLE: 45° three-quarter, eye-level], [LENS: 85mm, f/8, tack-sharp label], [STYLE: premium catalogue, true colour, negative space, no hands/text/watermark/props/distortion].
EXAMPLE: E-commerce photo of one 30ml amber glass serum bottle, black dropper cap, cream label, single centered hero, 70% of square frame, seamless warm-white sweep, large softbox upper-left, white fill right, soft shadow, 45° three-quarter, eye-level, 85mm, f/8, tack-sharp label, premium catalogue, true colour, negative space, no hands/text/watermark/props/distortion."""


def main():
    if os.path.isdir("/output"):
        path = os.path.join("/output", "entry.txt")
    else:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
