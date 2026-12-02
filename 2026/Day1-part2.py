# include file day1-part1.py
import importlib.util, pathlib

path = pathlib.Path(__file__).parent / "Day1-part1.py"
spec = importlib.util.spec_from_file_location("day1_part1", path)
day1_part1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(day1_part1)

numbers = day1_part1.numbers

# find the least 3 used numbers in the list
from collections import Counter
least_common_numbers = [num for num, count in Counter(numbers).most_common()[:-4:-1]]
# multiply them
from functools import reduce
import operator
result = reduce(operator.mul, least_common_numbers, 1)
print("Least common numbers:", least_common_numbers)
print("Product:", result)

# Least common numbers: [623, 908, 963]
# Product: 544753692 GOOD!
