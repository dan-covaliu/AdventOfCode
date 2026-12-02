# open file day4.txt an create a list where each item is a line from the file
import pathlib

with open(pathlib.Path(__file__).parent / "Day4.txt", "r") as f:
    day4Data = f.read().strip()

accessibleRolls = 0
matrix = [list(line) for line in day4Data.split("\n")]

def countNeighbors(i, j):
    count = 0
    if matrix[i][j] == '@':
        # Try 'N'
        if i-1 >= 0 and matrix[i-1][j] == '@':
            count += 1
        # Try 'NE'
        if i-1 >= 0 and j+1 < len(matrix[i]) and matrix[i-1][j+1] == '@':
            count += 1
        # Try 'E'
        if j+1 < len(matrix[i]) and matrix[i][j+1] == '@':
            count += 1
        # Try 'SE'
        if i+1 < len(matrix) and j+1 < len(matrix[i]) and matrix[i+1][j+1] == '@':
            count += 1
        # Try 'S'
        if i+1 < len(matrix) and matrix[i+1][j] == '@':
            count += 1
        # Try 'SW'
        if i+1 < len(matrix) and j-1 >= 0 and matrix[i+1][j-1] == '@':
            count += 1
        # Try 'W'
        if j-1 >= 0 and matrix[i][j-1] == '@':
            count += 1
        # Try 'NW'
        if i-1 >= 0 and j-1 >= 0 and matrix[i-1][j-1] == '@':
            count += 1
    return count

# iteratw through the matrix and check for the word "XMS"
for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        if matrix[i][j] == '@' and countNeighbors(i, j) < 4:
            accessibleRolls += 1

print("Accessible rolls:", accessibleRolls)

# Accessible rolls: 1508 GOOD!