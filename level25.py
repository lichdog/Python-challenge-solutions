"""Level 25 - imagine how they sound: lake1.wav..lake25.wav; each wav's frames
are a 60x60 RGB tile. Assemble 5x5 tiles -> picture reads 'decent'."""
import io, requests, wave
from PIL import Image
out = Image.new("RGB", (300, 300))
for i in range(1, 26):
    data = requests.get(f"http://www.pythonchallenge.com/pc/hex/lake{i}.wav",
                        auth=("butter", "fly"), timeout=60).content
    w = wave.open(io.BytesIO(data))
    frames = w.readframes(w.getnframes())
    tile = Image.frombytes("RGB", (60, 60), frames)
    out.paste(tile, (((i - 1) % 5) * 60, ((i - 1) // 5) * 60))
out.save("level25_decent.png")
print("saved level25_decent.png - reads: decent")
print("http://www.pythonchallenge.com/pc/hex/decent.html")
