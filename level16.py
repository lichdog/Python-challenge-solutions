"""Level 16 - let me get this straight: shift each row of mozart.gif so the
magenta (255,0,255) bar segments line up; the picture reads 'romance'."""
import io, requests
from PIL import Image
img = Image.open(io.BytesIO(requests.get("http://www.pythonchallenge.com/pc/return/mozart.gif", auth=("huge", "file"), timeout=60).content)).convert("RGB")
out = Image.new("RGB", img.size)
for y in range(img.height):
    row = [img.getpixel((x, y)) for x in range(img.width)]
    start = next((x for x, p in enumerate(row) if p == (255, 0, 255)), 0)
    row = row[start:] + row[:start]
    for x, p in enumerate(row):
        out.putpixel((x, y), p)
out.save("level16_romance.png")
print("saved level16_romance.png - reads: romance")
print("http://www.pythonchallenge.com/pc/return/romance.html")
