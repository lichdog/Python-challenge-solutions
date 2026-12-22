"""Level 9 - connect the dots: first+second coordinate lists draw a bull."""
import re, requests
html = requests.get("http://www.pythonchallenge.com/pc/return/good.html", auth=("huge", "file"), timeout=60).text
pts = []
for name in ("first", "second"):
    nums = [int(n) for n in re.search(name + r":\s*([\d,\s]+)", html).group(1).split(",") if n.strip()]
    pts += list(zip(nums[::2], nums[1::2]))
W, H = 80, 30
grid = [[" "] * W for _ in range(H)]
xs, ys = [p[0] for p in pts], [p[1] for p in pts]
for x, y in pts:
    grid[int((y - min(ys)) / (max(ys) - min(ys)) * (H - 1))][int((x - min(xs)) / (max(xs) - min(xs)) * (W - 1))] = "#"
print("\n".join("".join(r) for r in grid))
print("bull")
print("http://www.pythonchallenge.com/pc/return/bull.html")
