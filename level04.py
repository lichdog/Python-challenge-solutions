"""Level 4 - follow the chain of 'and the next nothing is N' pages (~250 hops)."""
import re, requests
s = requests.Session()
nothing = "12345"
for _ in range(400):
    text = s.get(f"http://www.pythonchallenge.com/pc/def/linkedlist.php?nothing={nothing}", timeout=60).text
    m = re.search(r"next nothing is (\d+)", text)
    if not m:
        if "Divide by two" in text:
            nothing = str(int(nothing) // 2); continue
        print(text.strip()); break
    nothing = m.group(1)
