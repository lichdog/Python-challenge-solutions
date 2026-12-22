"""Level 6 - channel.zip: follow nothing chain in the text files, collect zip comments."""
import io, re, zipfile, requests
blob = requests.get("http://www.pythonchallenge.com/pc/def/channel.zip", timeout=30).content
z = zipfile.ZipFile(io.BytesIO(blob))
nothing, comments = "90052", []
while True:
    name = f"{nothing}.txt"
    comments.append(z.getinfo(name).comment.decode())
    text = z.read(name).decode()
    m = re.search(r"Next nothing is (\d+)", text)
    if not m:
        print(text); break
    nothing = m.group(1)
print("".join(comments))  # HOCKEY -> 'it's in the air' -> oxygen
print("oxygen")
print("http://www.pythonchallenge.com/pc/def/oxygen.html")
