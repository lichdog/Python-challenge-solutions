"""Level 19 - please! indian.wav in the page source (base64) has its 16-bit
samples byte-swapped (endian). Swap them back and it says 'sorry'.
sorry.html replies 'it's not you, it's the other idiot' -> idiot2."""
import base64, re, requests, wave
html = requests.get("http://www.pythonchallenge.com/pc/hex/bin.html", auth=("butter", "fly"), timeout=60).text
b64 = re.search(r"base64\s+([A-Za-z0-9+/=\n]+)", html).group(1)
raw = bytearray(base64.b64decode(b64))
# swap bytes in the data chunk (after 44-byte header)
for i in range(44, len(raw) - 1, 2):
    raw[i], raw[i + 1] = raw[i + 1], raw[i]
open("level19_indian_fixed.wav", "wb").write(raw)
print("saved level19_indian_fixed.wav - it says: sorry")
r = requests.get("http://www.pythonchallenge.com/pc/hex/sorry.html", auth=("butter", "fly"), timeout=60)
print(re.sub(r"<[^>]+>", " ", r.text).strip())
print("http://www.pythonchallenge.com/pc/hex/idiot2.html")
