"""Level 32 - etch-a-sketch: solve the nonogram in up.txt (warmup.txt is the
9x9 practice). The picture is an arrow pointing up -> up.html, the end."""
import itertools, requests, sys
sys.setrecursionlimit(10000)
def parse(text):
    sections, cur = {}, None
    for line in text.splitlines():
        if line.startswith("#"):
            cur = line[1:].strip().lower(); sections[cur] = []
        elif cur and line.strip() != "":
            sections[cur].append([int(n) for n in line.split()])
    dims = sections["dimensions"][0]
    horiz = [v for k, v in sections.items() if k.startswith("horizontal")][0]
    vert = [v for k, v in sections.items() if k.startswith("vertical")][0]
    return dims, horiz, vert
def placements(clue, length):
    if not clue:
        yield [0] * length; return
    first, rest = clue[0], clue[1:]
    min_rest = sum(rest) + len(rest)
    for start in range(length - first - min_rest + 1):
        head = [0] * start + [1] * first
        if rest:
            for tail in placements(rest, length - len(head) - 1):
                yield head + [0] + tail
        else:
            yield head + [0] * (length - len(head))
def solve(horiz, vert, w, h):
    row_opts = [list(placements(c, w)) for c in horiz]
    col_opts = [list(placements(c, h)) for c in vert]
    grid = [[-1] * w for _ in range(h)]
    def consistent():
        for y in range(h):
            if not any(all(g == -1 or g == o for g, o in zip(grid[y], opt)) for opt in row_opts[y]):
                return False
        for x in range(w):
            col = [grid[y][x] for y in range(h)]
            if not any(all(g == -1 or g == o for g, o in zip(col, opt)) for opt in col_opts[x]):
                return False
        return True
    def propagate():
        changed = True
        while changed:
            changed = False
            for y in range(h):
                opts = [o for o in row_opts[y] if all(g == -1 or g == v for g, v in zip(grid[y], o))]
                if not opts: return False
                for x in range(w):
                    vals = {o[x] for o in opts}
                    if len(vals) == 1 and grid[y][x] == -1:
                        grid[y][x] = vals.pop(); changed = True
            for x in range(w):
                col = [grid[y][x] for y in range(h)]
                opts = [o for o in col_opts[x] if all(g == -1 or g == v for g, v in zip(col, o))]
                if not opts: return False
                for y in range(h):
                    vals = {o[y] for o in opts}
                    if len(vals) == 1 and grid[y][x] == -1:
                        grid[y][x] = vals.pop(); changed = True
        return True
    def search():
        saved = [row[:] for row in grid]
        if not propagate():
            restore(saved); return False
        if all(v != -1 for row in grid for v in row):
            return True
        # branch on row with fewest options
        best, best_opts = None, None
        for y in range(h):
            opts = [o for o in row_opts[y] if all(g == -1 or g == v for g, v in zip(grid[y], o))]
            if len(opts) > 1 and (best_opts is None or len(opts) < len(best_opts)):
                best, best_opts = y, opts
        for opt in best_opts:
            snap = [row[:] for row in grid]
            grid[best] = opt[:]
            if search(): return True
            restore(snap)
        restore(saved); return False
    def restore(snap):
        for y in range(h): grid[y][:] = snap[y]
    assert search(), "no solution"
    return grid
for name in ("warmup.txt", "up.txt"):
    text = requests.get(f"http://www.pythonchallenge.com/pc/rock/{name}",
                        auth=("kohsamui", "thailand"), timeout=60).text
    (w, h), horiz, vert = parse(text)
    grid = solve(horiz, vert, w, h)
    print(name)
    print("\n".join("".join("#" if v else "." for v in row) for row in grid))
print("up")
print("http://www.pythonchallenge.com/pc/rock/up.html")
