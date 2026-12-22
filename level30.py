"""Level 30 - relax: yankeedoodle.csv floats form a 139x53 image, and the
5th,5th,6th decimal digits of consecutive triples spell a hidden message."""
import re, requests
from PIL import Image
text = requests.get("http://www.pythonchallenge.com/pc/ring/yankeedoodle.csv",
                    auth=("repeat", "switch"), timeout=60).text
toks = re.findall(r"0\.\d+", text)
img = Image.new("L", (139, 53))
for i, tok in enumerate(toks):
    img.putpixel((i % 139, i // 139), int(float(tok) * 255))
img.transpose(Image.ROTATE_90).save("level30.png")
msg = "".join(chr(int(toks[i][5] + toks[i+1][5] + toks[i+2][6]))
              for i in range(0, len(toks) - 2, 3))
print(msg)
print("http://www.pythonchallenge.com/pc/ring/grandpa.html")
