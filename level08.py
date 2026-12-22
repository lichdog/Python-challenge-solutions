"""Level 8 - integrity: un/pw in the source are bz2-compressed; they unlock ../return/good.html."""
import ast, bz2, re, requests
html = requests.get("http://www.pythonchallenge.com/pc/def/integrity.html", timeout=60).text
un, pw = re.findall(r"(?:un|pw):\s*('(?:[^'\\]|\\.)*')", html)
user = bz2.decompress(ast.literal_eval(un).encode('latin-1')).decode()
password = bz2.decompress(ast.literal_eval(pw).encode('latin-1')).decode()
print(user, password)
r = requests.get("http://www.pythonchallenge.com/pc/return/good.html", auth=(user, password), timeout=60)
print(r.status_code)
print("http://www.pythonchallenge.com/pc/return/good.html")
