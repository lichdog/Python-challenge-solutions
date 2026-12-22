"""Level 15 - whom? Calendar shows Jan 26, a Monday, year 1xx6, leap year.
'Buy flowers for tomorrow', 'he is the second' (second youngest matching year).
Jan 27 of that year is Mozart's birthday (1756)."""
import calendar
years = [y for y in range(1006, 2000, 10)
         if calendar.isleap(y) and calendar.weekday(y, 1, 26) == calendar.MONDAY]
print(years)
year = years[-2]
print(year, "-> Jan 27: Mozart born", year)
print("mozart")
print("http://www.pythonchallenge.com/pc/return/mozart.html")
