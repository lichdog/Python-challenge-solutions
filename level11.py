"""Level 11 - odd/even: split cave.jpg pixels by (x+y) parity; one half reads 'evil'."""
import io, requests
from PIL import Image
img = Image.open(io.BytesIO(requests.get("http://www.pythonchallenge.com/pc/return/cave.jpg", auth=("huge", "file"), timeout=60).content)).convert("L")
for parity in (0, 1):
    out = Image.new("L", (img.width // 2, img.height // 2))
    for y in range(out.height):
        for x in range(out.width):
            out.putpixel((x, y), img.getpixel((2 * x + ((y + parity) % 2), 2 * y)))
    out.save(f"level11_parity{parity}.png")
print("saved level11_parity0.png / level11_parity1.png - one shows: evil")
print("http://www.pythonchallenge.com/pc/return/evil.html")
