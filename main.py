import os

ENTRY = """Lavender-Citrus Twist (original, inspired by Libre; not its formula) — one 10 g bottle.
On a 0.01 g scale, weigh fragrance/essential oils — Top: lavender 0.40 g, mandarin 0.30 g, blackcurrant 0.10 g, petitgrain 0.10 g. Heart (lavender carries through): orange blossom 0.30 g, jasmine 0.20 g. Base: musk 0.20 g, vanilla 0.15 g, cedar 0.15 g, ambergris accord (synthetic ambroxan) 0.10 g. Add perfumer's alcohol 8.00 g (total 10.00 g).
Mix: put alcohol in a clean spray bottle, add base, heart, then top; cap and swirl 1 minute. Macerate in a dark cupboard 7 days, swirling daily, then rest 2 days before spraying.
Safety: patch-test a dab inside your elbow and wait 24 hours; do not use if it itches or reddens."""


def main() -> None:
    path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:  # local fallback when /output is not writable
        path = os.path.join(os.getcwd(), "output", "entry.txt")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
