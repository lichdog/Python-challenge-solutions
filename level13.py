"""Level 13 - call him: phonebook.php is an XML-RPC service; 'Bert' is evil (level 12)."""
import requests, xmlrpc.client
class Transport(xmlrpc.client.Transport):
    verbose = False
    def request(self, host, handler, request_body, verbose=False):
        r = requests.post(f"https://{host}{handler}", data=request_body,
                          headers={"Content-Type": "text/xml"}, timeout=60)
        return self.parse_response(__import__("io").BytesIO(r.content))
proxy = xmlrpc.client.ServerProxy("http://www.pythonchallenge.com/pc/phonebook.php", transport=Transport())
print(proxy.phone("Bert"))  # 555-ITALY
print("italy")
print("http://www.pythonchallenge.com/pc/return/italy.html")
