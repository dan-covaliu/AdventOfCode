# open file day6.txt an create a list where each item is a line from the file
import pathlib

with open(pathlib.Path(__file__).parent / "Day6.txt", "r") as f:
    day6Data = f.read().strip().split("\n")

operations = list(day6Data[len(day6Data) - 1] .split())
terms = [list(line.split()) for line in day6Data[:-1]]
transposed_terms = list(zip(*terms))
results = []
for t, op in zip(transposed_terms, operations):
  result =0
  if op == '+':
    result = sum(map(int, t))
  elif op == '*':
    result = 1
    for num in t:
      result *= int(num)
  results.append(result)
print ("Sum of results:", sum (results))

# Sum of results: 6299564383938 GOOD!