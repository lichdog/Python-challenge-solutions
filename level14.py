"""Level 14 - walk around: wire.png is 10000x1; wrap it spirally into 100x100 (a cat, Uzi)."""
import io, requests
from PIL import Image
wire = Image.open(io.BytesIO(requests.get("http://www.pythonchallenge.com/pc/return/wire.png", auth=("huge", "file"), timeout=60).content)).convert("RGB")
px = [wire.getpixel((x, 0)) for x in range(wire.width)]
out = Image.new("RGB", (100, 100))
x = y = 0; dx, dy = 1, 0; i = 0
for length in [100] + [n for n in range(99, 0, -1) for _ in range(2)]:
    for _ in range(length):
        out.putpixel((x, y), px[i]); i += 1
        x, y = x + dx, y + dy
    x, y = x - dx, y - dy
    dx, dy = -dy, dx
    x, y = x + dx, y + dy
out.save("level14_cat.png")
print("saved level14_cat.png - a cat; the next page says his name is Uzi")
print("uzi")
print("http://www.pythonchallenge.com/pc/return/uzi.html")
