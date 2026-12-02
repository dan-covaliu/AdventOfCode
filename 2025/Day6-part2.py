import re

with open('2025/Day6.txt') as f:
    day6Data = f.read().split('\n')

# day6Data = '''123 328  51 64 
#  45 64  387 23 
#   6 98  215 314
# *   +   *   +  '''.split('\n')

def nextOperator(s, start=0):
    match = re.search(r'[\+\*]', s[start:])
    if not match:
        return -1
    i = start + match.start()
    return i

operatorPosition = 0
operators = day6Data[-1]
blockResults = []
while operatorPosition >= 0:
    # find first occurrence of + or * in the last line
    operator = operators[operatorPosition]
    nextOperatorPosition = nextOperator(operators, operatorPosition + 1)
    numpos = nextOperatorPosition - 1 if nextOperatorPosition >= 0 else len(operators)

    result = 0 if operator == '+' else 1
    for c in range(operatorPosition, numpos):
        if operator == '+':
            # create a number by looping down the column
            numberStr = ''
            for r in range(len(day6Data)-1):
                digit = day6Data[r][c:c+1]
                numberStr += digit
            result += int(numberStr)
        elif operator == '*':
            # create a number by looping down the column
            numberStr = ''
            for r in range(len(day6Data)-1):
                digit = day6Data[r][c:c+1]
                numberStr += digit
            result *= int(numberStr)
    blockResults.append(result)

    operatorPosition = nextOperatorPosition

print("Block results:", blockResults)
print("Sum of block results:", sum(blockResults))

# 11950004803933 too low
# Sum of block results: 11950004808442 GOOD!