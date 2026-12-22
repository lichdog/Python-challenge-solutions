"""Level 10 - bull: a = [1, 11, 21, 1211, 111221, ...] look-and-say; len(a[30])?"""
import itertools
a = "1"
for _ in range(30):
    a = "".join(str(len(list(g))) + d for d, g in itertools.groupby(a))
print(len(a))
print(f"http://www.pythonchallenge.com/pc/return/{len(a)}.html")
