"""Level 1 - Caesar shift by 2 (K->M, O->Q, E->G in the picture). Apply to 'map'."""
import string
table = str.maketrans(string.ascii_lowercase, string.ascii_lowercase[2:] + string.ascii_lowercase[:2])
answer = "map".translate(table)
print(answer)
print(f"http://www.pythonchallenge.com/pc/def/{answer}.html")
