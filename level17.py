"""Level 17 - eat? Follow busynothing chain (like level 4) collecting the
'info' cookie from each response: together they are bz2 data. It says to call
Mozart's father (Leopold, via level 13 phonebook) and tell him the flowers
are on their way - by sending that text back as the 'info' cookie."""
import bz2, io, re, requests, urllib.parse, xmlrpc.client
s = requests.Session(); nothing, infos = "12345", []
for _ in range(300):
    r = s.get(f"http://www.pythonchallenge.com/pc/def/linkedlist.php?busynothing={nothing}", timeout=60)
    infos.append(r.cookies.get("info", ""))
    m = re.search(r"next busynothing is (\d+)", r.text)
    if not m:
        break
    nothing = m.group(1)
msg = bz2.decompress(urllib.parse.unquote_to_bytes("".join(infos))).decode()
print(msg)
class Transport(xmlrpc.client.Transport):
    verbose = False
    def request(self, host, handler, request_body, verbose=False):
        r = requests.post(f"https://{host}{handler}", data=request_body,
                          headers={"Content-Type": "text/xml"}, timeout=60)
        return self.parse_response(io.BytesIO(r.content))
proxy = xmlrpc.client.ServerProxy("http://www.pythonchallenge.com/pc/phonebook.php", transport=Transport())
print("Leopold:", proxy.phone("Leopold"))
r = requests.get("http://www.pythonchallenge.com/pc/return/romance.html",
                 auth=("huge", "file"), cookies={"info": "the flowers are on their way"}, timeout=60)
print(re.sub(r"<[^>]+>", " ", r.text).strip())
print("balloons")
print("http://www.pythonchallenge.com/pc/return/balloons.html")
