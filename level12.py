"""Level 12 - dealing evil: evil2.gfx is 5 interleaved images; deal bytes into 5 files."""
import requests
data = requests.get("http://www.pythonchallenge.com/pc/return/evil2.gfx", auth=("huge", "file"), timeout=60).content
for i in range(5):
    open(f"level12_{i}.jpg", "wb").write(data[i::5])
print("saved level12_0..4.jpg - they spell: dis proportional (last says 'ity' is extra)")
print("disproportional")
print("http://www.pythonchallenge.com/pc/return/disproportional.html")
