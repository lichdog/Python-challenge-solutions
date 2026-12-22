"""Level 18 - can you tell the difference? deltas.gz holds two hex dumps side
by side. Diffing the two columns and grouping bytes by diff marker (+/-/ )
gives three PNGs: 'butter', 'fly', and '../hex/bin.html'."""
import difflib, gzip, requests
raw = gzip.decompress(requests.get("http://www.pythonchallenge.com/pc/return/deltas.gz",
                                   auth=("huge", "file"), timeout=60).content).decode()
left, right = [], []
for line in raw.splitlines():
    left.append(line[:53]); right.append(line[56:])
outs = {"+": bytearray(), "-": bytearray(), " ": bytearray()}
for line in difflib.ndiff(left, right):
    outs[line[0]] += bytes(int(b, 16) for b in line[2:].split())
for i, key in enumerate("+- "):
    open(f"level18_{i}.png", "wb").write(outs[key])
print("saved level18_0/1/2.png - they read: butter / fly / ../hex/bin.html")
print("http://www.pythonchallenge.com/pc/hex/bin.html  (auth: butter / fly)")
