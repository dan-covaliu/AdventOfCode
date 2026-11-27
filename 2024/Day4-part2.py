with open("2024/Day4.txt", "r") as f:
    day4Data = f.read().strip()

matrix = [list(line) for line in day4Data.split('\n')]

# The following 4 patterns represent 4 different ways to form an X with the letters M, A, and S, where A is always in the center.
# M M
#  A
# S S

# M S
#  A
# M S

# S M
#  A
# S M

# S S
#  A
# M M

# find all occurrences of the 'X' patterns in the matrix.
# We'll iterate through each cell in the matrix; if the cell contains A, we'll check the surrounding cells to see if they form one of the X patterns. 
def is_valid(x, y):
    if matrix[x][y] != 'A':
        return False
    patterns = [
        (('M', 'M'), ('S', 'S')),  # Pattern 1
        (('M', 'S'), ('M', 'S')),  # Pattern 2
        (('S', 'M'), ('S', 'M')),  # Pattern 3
        (('S', 'S'), ('M', 'M'))   # Pattern 4
    ]
    for top, bottom in patterns:
        if (x > 0 and x < len(matrix) - 1 and
            y > 0 and y < len(matrix[0]) - 1 and
            matrix[x-1][y-1] == top[0] and matrix[x-1][y+1] == top[1] and
            matrix[x+1][y-1] == bottom[0] and matrix[x+1][y+1] == bottom[1]):
            return True
    return False

# iterate through the matrix and check for valid 'X' patterns
count = 0
for i in range(len(matrix)):
    for j in range(len(matrix[0])):
        if is_valid(i, j):
            count += 1

print("Total number of valid 'X' patterns found:", count)

# Toal number of valid 'X' patterns found: 1835 GOOD!