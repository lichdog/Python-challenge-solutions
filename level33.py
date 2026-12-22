"""Level 33 (bonus) - 33 bottles of beer on the wall: beer.html shows
beer1.jpg; the real puzzle image is beer2.png. Hint: "If you are blinded
by the light, remove its power... Then from the ashes, fair and square,
another truth at you will glare."

Repeatedly remove the brightest remaining grey value. After each removal
the remaining pixel count is a perfect square, and reshaping the survivors
(in original order) into that square reveals a letter. Most stages spell
noise ("x...x vinegar wine mold inoslo"), but eight letters are drawn
inside a square frame; those boxed letters spell the answer: gremlins.
That page is the "Temporary End" of the challenge.

The script saves every stage as beer33-stage-<value>.png next to itself so
the letters can be read; the transcription below is what those images show.
"""
import io, math, requests
from PIL import Image

# Letters read from the stage images, in removal order.
LETTERS = {
    193: "x", 187: "x", 181: "x", 175: "x", 169: "x", 163: "x",
    157: "x", 151: "x", 145: "x", 139: "x", 133: "x", 127: "v",
    121: "i", 115: "n", 109: "e", 103: "g", 97: "a", 91: "r",
    85: "w", 79: "i", 73: "n", 67: "e", 61: "m", 55: "o",
    49: "l", 43: "d", 37: "i", 31: "n", 25: "o", 19: "s",
    13: "l", 7: "o",
}

def longest_run(flags):
    best = cur = 0
    for f in flags:
        cur = cur + 1 if f else 0
        best = max(best, cur)
    return best

def is_boxed(pixels, side):
    """A framed letter has a bright square border: a long horizontal run
    and an equally long vertical run among the brightest survivors."""
    threshold = max(pixels) - 5
    row = max(longest_run([pixels[y * side + x] > threshold
                           for x in range(side)]) for y in range(side))
    col = max(longest_run([pixels[y * side + x] > threshold
                           for y in range(side)]) for x in range(side))
    return row >= 30 and col >= 30 and abs(row - col) <= 2 and side > 50

data = requests.get("http://www.pythonchallenge.com/pc/rock/beer2.png",
                    auth=("kohsamui", "thailand"), timeout=60).content
pixels = list(Image.open(io.BytesIO(data)).convert("L").getdata())

boxed = []
for value in sorted(set(pixels), reverse=True):
    rest = [p for p in pixels if p < value]  # remove this brightness
    side = math.isqrt(len(rest))
    if not rest or side * side != len(rest):
        continue
    stage = Image.new("L", (side, side))
    stage.putdata(rest)
    stage.save(f"beer33-stage-{value}.png")
    letter = LETTERS[value]
    framed = is_boxed(rest, side)
    print(f"remove >={value}: {side}x{side} letter {letter!r}"
          + (" (boxed)" if framed else ""))
    if framed:
        boxed.append(letter)

answer = "".join(boxed)
print(answer)
print(f"http://www.pythonchallenge.com/pc/rock/{answer}.html")
