"""Level 24 - from top to bottom: BFS through maze.png (non-white = path)
from entrance (640,0) to exit (1,640). Red channel of every second pixel
along the path is a zip containing maze.jpg, which reads 'lake'."""
import collections, io, requests, zipfile
from PIL import Image
img = Image.open(io.BytesIO(requests.get("http://www.pythonchallenge.com/pc/hex/maze.png",
                                         auth=("butter", "fly"), timeout=60).content)).convert("RGB")
start, goal = (640, 0), (1, 640)
prev = {start: None}; queue = collections.deque([start])
while queue:
    x, y = queue.popleft()
    if (x, y) == goal: break
    for nx, ny in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
        if 0 <= nx < img.width and 0 <= ny < img.height and (nx, ny) not in prev \
           and img.getpixel((nx, ny)) != (255, 255, 255):
            prev[(nx, ny)] = (x, y); queue.append((nx, ny))
path, node = [], goal
while node: path.append(node); node = prev[node]
path.reverse()
blob = bytes(img.getpixel(p)[0] for p in path[2::2])
z = zipfile.ZipFile(io.BytesIO(blob))
print(z.namelist())
open("level24_maze.jpg", "wb").write(z.read(z.namelist()[0]))
print("saved level24_maze.jpg - reads: lake")
print("http://www.pythonchallenge.com/pc/hex/lake.html")
