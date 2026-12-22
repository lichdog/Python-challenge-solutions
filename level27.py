"""Level 27 - between the tables: zigzag.gif palette is greyscale. Translate
pixel indices through the palette, compare with the next pixel; the differing
bytes are bz2 text full of Python keywords. The non-keywords are the answer:
repeat / switch (new credentials) and ../ring/bell.html."""
import bz2, io, keyword, requests
from PIL import Image
img = Image.open(io.BytesIO(requests.get("http://www.pythonchallenge.com/pc/hex/zigzag.gif",
                                         auth=("butter", "fly"), timeout=60).content))
table = bytes(img.getpalette()[::3])
data = bytes(img.getdata())
mapped = data.translate(table)
diff = bytes(b for a, b in zip(mapped[:-1], data[1:]) if a != b)
words = bz2.decompress(diff).decode().split()
print(sorted(set(w for w in words if w not in keyword.kwlist)))
print("http://www.pythonchallenge.com/pc/ring/bell.html  (auth: repeat / switch)")
