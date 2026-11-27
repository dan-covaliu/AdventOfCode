import re

with open("2024/Day3.txt", "r") as f:
    day3Data = ''.join(f.read().strip().split('\n'))

def firstTerm(mul):
    return int(mul.split('(')[1].split(',')[0])

def secondTerm(mul):
    return int(mul.split(',')[1].split(')')[0])

firstTerms = map(firstTerm, re.findall(r'mul\([0-9]{1,3},[0-9]{1,3}\)', day3Data))
secondTerms = map(secondTerm, re.findall(r'mul\([0-9]{1,3},[0-9]{1,3}\)', day3Data))

total = sum(a * b for a, b in zip(firstTerms, secondTerms, strict=True))
print("Total1:", total)

# Total1: 183669043 GOOD!