import re

with open("2024/Day3.txt", "r") as f:
    day3Data = ''.join(f.read().strip().split('\n'))

# add a new line before each 'do()' (except the first one) and each 'don't' to make it easier to read
day3Data = day3Data.replace("do()", "\ndo()")
day3Data = day3Data.replace("don't()", "\ndon't()")

day3DataLines = day3Data.split('\n')


def firstTerm(mul):
    return int(mul.split('(')[1].split(',')[0])

def secondTerm(mul):
    return int(mul.split(',')[1].split(')')[0])

# remove lines that start with don't()
day3DataDo = [line for line in day3DataLines if not line.startswith("don't()")]



firstTerms = map(firstTerm, re.findall(r'mul\([0-9]{1,3},[0-9]{1,3}\)', ''.join(day3DataDo)))
secondTerms = map(secondTerm, re.findall(r'mul\([0-9]{1,3},[0-9]{1,3}\)', ''.join(day3DataDo)))

total = sum(a * b for a, b in zip(firstTerms, secondTerms, strict=True))
print("Total2:", total)

# Total2: 59097164 GOOD!