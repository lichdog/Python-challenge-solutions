"""Level 22 - emulate: white.gif is an animated joystick. The white pixel's
offset from centre in each frame is a movement; tracing them draws letters."""
import io, requests
from PIL import Image
gif = Image.open(io.BytesIO(requests.get("http://www.pythonchallenge.com/pc/hex/white.gif",
                                         auth=("butter", "fly"), timeout=60).content))
letters, pts, x, y = [], [], 0, 0
try:
    while True:
        frame = gif.convert("RGB")
        white = [(px, py) for py in range(frame.height) for px in range(frame.width)
                 if frame.getpixel((px, py)) == (8, 8, 8)]
        cx, cy = frame.width // 2, frame.height // 2
        dx = sum(p[0] for p in white) // len(white) - cx
        dy = sum(p[1] for p in white) // len(white) - cy
        if dx == 0 and dy == 0 and pts:
            letters.append(pts); pts = []; x = y = 0
        x += dx; y += dy; pts.append((x, y))
        gif.seek(gif.tell() + 1)
except EOFError:
    pass
if pts: letters.append(pts)
for pts in letters:
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    grid = [[" "] * (max(xs) - min(xs) + 1) for _ in range(max(ys) - min(ys) + 1)]
    for px, py in pts: grid[py - min(ys)][px - min(xs)] = "#"
    print("\n".join("".join(r) for r in grid)); print()
print("bonus")
print("http://www.pythonchallenge.com/pc/hex/bonus.html")
