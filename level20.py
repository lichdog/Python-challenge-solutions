"""Level 20 - go away! unreal.jpg claims to be 2123456789 bytes. Range
requests past the image reveal messages, ending with 'invader!'. At the very
end: 'the password is your new nickname in reverse' (= redavni) and a zip
hiding at offset 1152983631, containing level 21."""
import io, re, requests, zipfile
A = ("butter", "fly"); url = "http://www.pythonchallenge.com/pc/hex/unreal.jpg"
def ranged(start):
    r = requests.get(url, auth=A, headers={"Range": f"bytes={start}-"}, timeout=60)
    end = int(r.headers["content-range"].split("-")[1].split("/")[0])
    return r.content, end
data, end = ranged(30203)
while True:
    print(data.decode().strip())
    try:
        data, end = ranged(end + 1)
    except Exception:
        break
tail, _ = ranged(2123456788)
print(tail.decode().strip(), "->", tail.decode().strip()[::-1])
prev, _ = ranged(2123456743)
print(prev.decode().strip())
offset = int(re.search(rb"(\d+)", prev).group(1))
blob, _ = ranged(offset)
z = zipfile.ZipFile(io.BytesIO(blob))
print(z.namelist())
print(z.read("readme.txt", pwd=b"redavni").decode())
open("package.pack", "wb").write(z.read("package.pack", pwd=b"redavni"))
print("saved package.pack for level 21")
