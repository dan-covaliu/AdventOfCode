import pathlib

# read file Day1.txt into ordered list, descending
with open(pathlib.Path(__file__).parent / "Day1.txt", "r") as f:
    numbers = sorted([int(line.strip()) for line in f], reverse=True)

# find the most 3 used numbers in the list
from collections import Counter
most_common_numbers = [num for num, count in Counter(numbers).most_common(3)]
# multiply them
from functools import reduce
import operator
result = reduce(operator.mul, most_common_numbers, 1)
print("Most common numbers:", most_common_numbers)
print("Product:", result)

# Most common numbers: [742, 373, 361]
# Product: 99912526 GOOD!