"""Level 7 - oxygen.png: grey pixels in the middle row encode ASCII, twice."""
import io, re, requests
from PIL import Image
img = Image.open(io.BytesIO(requests.get("http://www.pythonchallenge.com/pc/def/oxygen.png", timeout=60).content)).convert("RGB")
y = img.height // 2
vals = [img.getpixel((x, y))[0] for x in range(0, img.width, 7) if img.getpixel((x, y))[0] == img.getpixel((x, y))[1] == img.getpixel((x, y))[2]]
msg = "".join(chr(v) for v in vals)
print(msg)
nums = [int(n) for n in re.findall(r"\d+", msg.split("[")[-1])]
answer = "".join(chr(n) for n in nums)
print(answer)
print(f"http://www.pythonchallenge.com/pc/def/{answer}.html")
