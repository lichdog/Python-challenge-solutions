"""Level 28 - many pairs ring-ring: bell.png green channel, take pairs of
pixels; where |a-b| != 42, the difference is an ASCII character."""
import io, requests
from PIL import Image
img = Image.open(io.BytesIO(requests.get("http://www.pythonchallenge.com/pc/ring/bell.png",
                                         auth=("repeat", "switch"), timeout=60).content)).convert("RGB")
green = [p[1] for p in img.getdata()]
msg = "".join(chr(abs(a - b)) for a, b in zip(green[::2], green[1::2]) if abs(a - b) != 42)
print(msg)
print("http://www.pythonchallenge.com/pc/ring/guido.html")
