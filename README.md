# Python Challenge solutions

Solutions to [The Python Challenge](http://www.pythonchallenge.com/) levels 0-33 (33 is the bonus level),
one self-contained script per level. Each script fetches what it needs from the
site, derives the answer, and prints it plus the next level's URL.

## Run

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python level00.py
```

Some scripts save an image next to themselves (the picture that contains the
answer). Level 4 and 17 follow ~250-page chains and take a minute or two;
be polite to the site and don't parallelise them.

## Answers

| Level | Title | Answer / next | Technique |
|---|---|---|---|
| 0 | warming up | 274877906944 | 2**38 in the URL |
| 1 | What about making trans? | ocr | Caesar shift +2 |
| 2 | OCR | equality | rare characters in page source |
| 3 | re | linkedlist | regex, 3 bodyguards each side |
| 4 | follow the chain | peak.html | follow `nothing` chain, divide by two once |
| 5 | peak hell | channel | unpickle banner.p, run-length rows |
| 6 | now there are pairs | oxygen | zip chain + file comments spell HOCKEY |
| 7 | smarty | integrity | grey row of oxygen.png is ASCII, twice |
| 8 | working hard? | huge / file -> good.html | bz2 credentials in source |
| 9 | connect the dots | bull | plot coordinate lists |
| 10 | what are you looking at? | 5808 | look-and-say, len(a[30]) |
| 11 | odd even | evil | split cave.jpg by pixel parity |
| 12 | dealing evil | disproportional | evil2.gfx dealt into 5 images |
| 13 | call him | italy | XML-RPC phonebook, phone("Bert") = 555-ITALY |
| 14 | walk around | uzi | wire.png wrapped spirally into 100x100 cat |
| 15 | whom? | mozart | leap year, Jan 26 Monday, 1xx6, second youngest = 1756 |
| 16 | let me get this straight | romance | align magenta bars in mozart.gif rows |
| 17 | eat? | balloons | busynothing chain, info cookies = bz2, call Leopold |
| 18 | can you tell the difference? | butter / fly -> hex/bin.html | diff two hex columns in deltas.gz |
| 19 | please! | idiot2 | indian.wav samples are byte-swapped; says "sorry" |
| 20 | go away! | invader, password redavni | HTTP Range requests past unreal.jpg, hidden zip |
| 21 | package.pack | copper | repeated zlib/bz2/reverse, log draws the word* |
| 22 | emulate | bonus | white.gif joystick movements trace letters |
| 23 | what is this module? | ambiguity | rot13 "in the face of what?" -> import this |
| 24 | from top to bottom | lake | BFS maze, red channel of path is a zip |
| 25 | imagine how they sound | decent | 25 wav files are 60x60 image tiles |
| 26 | be a man - apologize! | speedboat | brute-force one wrong byte in mybroken.zip by CRC |
| 27 | between the tables | repeat / switch -> ring/bell.html | zigzag.gif palette diff is bz2 keywords |
| 28 | many pairs ring-ring | guido | green-channel pair differences, ignoring 42 |
| 29 | silence! | yankeedoodle | whitespace line lengths are bz2 |
| 30 | relax you are on 30 | grandpa | csv floats: image + hidden digit message |
| 31 | UFOs? | arecibo | regenerate Mandelbrot window, diff with gif |
| 32 | etch-a-sketch | up | nonogram solver (warmup.txt, then up.txt) |
| 33 | 33 bottles of beer on the wall | gremlins | beer2.png: strip brightest grey, reshape square, boxed letters |

\* Level 21 was not executed in the environment where this repo was built:
the downloaded `package.pack` failed an execution-risk check there and was
not unpacked. The script implements the standard derivation and the next
page (`copper.html`, level 22) was verified live. Run it locally to see the
log drawing.

Level 33 is the bonus level after 32 (`beer.html`); its answer,
`gremlins.html`, is the "Temporary End" page.

Credentials along the way: huge/file (levels 8-17), butter/fly (18-27),
repeat/switch (28-30), kohsamui/thailand (31-32).
