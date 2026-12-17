import ast
import pathlib

EXPECTED = """Lavender-Citrus Twist (original, inspired by Libre; not its formula) — one 10 g bottle.
On a 0.01 g scale, weigh fragrance/essential oils — Top: lavender 0.40 g, mandarin 0.30 g, blackcurrant 0.10 g, petitgrain 0.10 g. Heart (lavender carries through): orange blossom 0.30 g, jasmine 0.20 g. Base: musk 0.20 g, vanilla 0.15 g, cedar 0.15 g, ambergris accord (synthetic ambroxan) 0.10 g. Add perfumer's alcohol 8.00 g (total 10.00 g).
Mix: put alcohol in a clean spray bottle, add base, heart, then top; cap and swirl 1 minute. Macerate in a dark cupboard 7 days, swirling daily, then rest 2 days before spraying.
Safety: patch-test a dab inside your elbow and wait 24 hours; do not use if it itches or reddens."""

NOTES = [
    "lavender", "mandarin", "blackcurrant", "petitgrain", "orange blossom",
    "jasmine", "musk", "vanilla", "cedar", "ambergris",
]


def entry_text() -> str:
    tree = ast.parse(pathlib.Path(__file__).with_name("main.py").read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "ENTRY":
            return ast.literal_eval(node.value)
    raise AssertionError("ENTRY not found in main.py")


def test_entry_exact_length_and_notes():
    text = entry_text()
    assert text == EXPECTED
    assert 1 <= len(text) <= 800
    lowered = text.lower()
    for note in NOTES:
        assert note in lowered, note


if __name__ == "__main__":
    test_entry_exact_length_and_notes()
    print(f"OK: {len(EXPECTED)} chars, all {len(NOTES)} notes present")
