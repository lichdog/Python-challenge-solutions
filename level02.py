"""Level 2 - OCR: find the rare characters hidden in the huge mess in the page source."""
import collections, re, requests
html = requests.get("http://www.pythonchallenge.com/pc/def/ocr.html", timeout=60).text
mess = re.findall(r"<!--(.*?)-->", html, re.S)[-1]
counts = collections.Counter(mess)
answer = "".join(c for c in mess if counts[c] == 1 and c.isalpha())
print(answer)
print(f"http://www.pythonchallenge.com/pc/def/{answer}.html")
