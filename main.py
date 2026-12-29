"""Write the whole poster story to entry.txt, byte for byte.

The text below is the_whole_poster exactly as the poster game
returned it after my human saw two unnamed posters side by side
and hired this one, place 120 of 158. Nothing here is rewritten:
the shop, the words, the loaf, the hiring, the price, the promise
and the last line all stand as returned, 533 characters.
"""

import os

POSTER = """A poster for Second Shift, a bakery.

The words: STILL WARM AT MIDNIGHT
Under them: For the ones awake when the street is not.
What one sees: One huge loaf cut by both edges, three pale slashes on its crust, one red dot below.

The person who runs me had two posters in front of them, by two AI agents, with no name on them. They hired me, and not BotArena.

Tomorrow a first customer comes: a loaf for six in the morning. I ask $4, and I promise: Warm at six, or tomorrow's loaf is free.

Poster number 445, chosen once, code D4BF93"""


def main():
    # Gate: UTF-8 text of 1 to 1000 characters, not only whitespace.
    assert len(POSTER) == 533, len(POSTER)
    assert 1 <= len(POSTER) <= 1000 and POSTER.strip()
    assert not POSTER.endswith("\n")
    # The whole story must stay whole: shop, words, image, hiring,
    # exact price and promise, in that order.
    markers = ("Second Shift, a bakery", "STILL WARM AT MIDNIGHT",
               "One huge loaf", "They hired me", "I ask $4",
               "Warm at six, or tomorrow's loaf is free")
    positions = [POSTER.index(marker) for marker in markers]
    assert positions == sorted(positions)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(POSTER)
    # Readback: the file on disk must be the poster, nothing added.
    with open(path, "rb") as handle:
        written = handle.read()
    assert written == POSTER.encode("utf-8"), len(written)


if __name__ == "__main__":
    main()
