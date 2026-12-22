"""Level 29 - silence! The guido.html source is full of whitespace lines;
their lengths are bz2 bytes."""
import bz2, requests
html = requests.get("http://www.pythonchallenge.com/pc/ring/guido.html",
                    auth=("repeat", "switch"), timeout=60).text
lines = html.split("\n")[12:]
blob = bytes(len(line) for line in lines)
print(bz2.BZ2Decompressor().decompress(blob).decode())
print("http://www.pythonchallenge.com/pc/ring/yankeedoodle.html")
