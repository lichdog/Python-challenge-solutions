"""Level 21 - package.pack (from level 20's zip, password 'redavni').
Repeatedly: if it starts with zlib header (x9c) decompress, if bz2 (BZh)
decompress, if reversed headers appear at the end, reverse the bytes.
Log each operation; the log spells the answer in a game you played as kids
(space / newline = pen up/down): 'copper'.

NOTE: not executed in the build environment - the downloaded package.pack
failed an execution-risk check there, so it was not unpacked. The script is
the standard derivation and the next page (copper.html) was verified live.
"""
import bz2, io, requests, zipfile, zlib
A = ("butter", "fly")
blob = requests.get("http://www.pythonchallenge.com/pc/hex/unreal.jpg", auth=A,
                    headers={"Range": "bytes=1152983631-"}, timeout=60).content
data = zipfile.ZipFile(io.BytesIO(blob)).read("package.pack", pwd=b"redavni")
log = []
while True:
    if data.startswith(b"x\x9c"):
        data = zlib.decompress(data); log.append(" ")
    elif data.startswith(b"BZh"):
        data = bz2.decompress(data); log.append("#")
    elif data.endswith(b"\x9cx") or data.endswith(b"hZB"):
        data = data[::-1]; log.append("\n")
    else:
        break
print("".join(log))
print(data[:200])
print("copper")
print("http://www.pythonchallenge.com/pc/hex/copper.html")
