"""Level 26 - be a man, apologize! mybroken.zip (from level 24's zip) has one
wrong byte. Brute-force the single-byte change that makes the CRC match;
the repaired gif reads 'speedboat'. (Originally you emailed Leopold for the
md5; CRC alone is enough.)"""
import binascii, collections, io, requests, struct, zipfile, zlib
from PIL import Image
# re-derive level 24's zip from the maze
img = Image.open(io.BytesIO(requests.get("http://www.pythonchallenge.com/pc/hex/maze.png",
                                         auth=("butter", "fly"), timeout=60).content)).convert("RGB")
start, goal = (640, 0), (1, 640); prev = {start: None}; q = collections.deque([start])
while q:
    x, y = q.popleft()
    if (x, y) == goal: break
    for nx, ny in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
        if 0 <= nx < 641 and 0 <= ny < 641 and (nx, ny) not in prev and img.getpixel((nx, ny)) != (255, 255, 255):
            prev[(nx, ny)] = (x, y); q.append((nx, ny))
path, node = [], goal
while node: path.append(node); node = prev[node]
path.reverse()
blob = bytes(img.getpixel(p)[0] for p in path[2::2])
broken = zipfile.ZipFile(io.BytesIO(blob)).read("mybroken.zip")
z = zipfile.ZipFile(io.BytesIO(broken)); info = z.infolist()[0]
nlen, elen = struct.unpack("<HH", broken[26:30]); start = 30 + nlen + elen
comp = broken[start:start + info.compress_size]
for i in range(len(comp)):
    for v in range(256):
        if v == comp[i]: continue
        try: out = zlib.decompress(comp[:i] + bytes([v]) + comp[i+1:], -15)
        except zlib.error: continue
        if binascii.crc32(out) & 0xffffffff == info.CRC:
            open("level26_speedboat.gif", "wb").write(out)
            print(f"fixed byte {i}: {comp[i]} -> {v}")
            print("saved level26_speedboat.gif - reads: speedboat")
            print("http://www.pythonchallenge.com/pc/hex/speedboat.html")
            raise SystemExit
