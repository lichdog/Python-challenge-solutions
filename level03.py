"""Level 3 - one small letter, exactly three big bodyguards on each side."""
import re, requests
html = requests.get("http://www.pythonchallenge.com/pc/def/equality.html", timeout=60).text
mess = re.findall(r"<!--(.*?)-->", html, re.S)[-1]
answer = "".join(re.findall(r"[^A-Z][A-Z]{3}([a-z])[A-Z]{3}[^A-Z]", mess))
print(answer)
print(f"http://www.pythonchallenge.com/pc/def/{answer}.php")
