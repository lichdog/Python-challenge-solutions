"""Level 5 - peak hell: unpickle banner.p; each row is (char, count) runs."""
import pickle, requests
data = pickle.loads(requests.get("http://www.pythonchallenge.com/pc/def/banner.p", timeout=60).content)
for row in data:
    print("".join(ch * n for ch, n in row))
print("channel")
print("http://www.pythonchallenge.com/pc/def/channel.html")
