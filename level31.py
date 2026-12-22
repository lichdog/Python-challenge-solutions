"""Level 31 - UFOs? grandpa.jpg is in Koh Samui, Thailand (credentials
kohsamui/thailand). mandelbrot.gif: regenerate the Mandelbrot set for the
window in the page (left=0.34 top=0.57 width=0.036 height=0.027, 128
iterations) and diff against the gif; the differing pixels form the
Arecibo message bitmap -> 'arecibo'."""
import io, requests
from PIL import Image
A = ("kohsamui", "thailand")
gif = Image.open(io.BytesIO(requests.get("http://www.pythonchallenge.com/pc/rock/mandelbrot.gif",
                                         auth=A, timeout=60).content)).convert("L")
W, H = gif.size
left, top, width, height = 0.34, 0.57, 0.036, 0.027
out = Image.new("L", (W, H))
for j in range(H):
    for i in range(W):
        c = complex(left + width * i / W, top - height * j / H)
        z, n = 0j, 0
        while n < 128 and abs(z) <= 2:
            z = z * z + c; n += 1
        out.putpixel((i, j), 255 if gif.getpixel((i, j)) != n else 0)
out.save("level31_diff.png")
print("saved level31_diff.png - differing pixels form the Arecibo message")
print("arecibo")
print("http://www.pythonchallenge.com/pc/rock/arecibo.html")
