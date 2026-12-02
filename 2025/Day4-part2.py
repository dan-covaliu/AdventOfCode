# include file day4-part1.py
import importlib.util, pathlib

path = pathlib.Path(__file__).parent / "Day4-part1.py"
spec = importlib.util.spec_from_file_location("day4_part1", path)
day4_part1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(day4_part1)

removedRollsCount = 0
accessibleRolls = []
matrix = day4_part1.matrix

def findAccessibleRolls():
    global removedRollsCount
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if matrix[i][j] == '@' and day4_part1.countNeighbors(i, j) < 4:
                accessibleRolls.append((i, j))
                removedRollsCount += 1
    return

def removeAccessibleRolls():
    for i, j in accessibleRolls:
        matrix[i][j] = '.'
    accessibleRolls.clear()
    return

findAccessibleRolls()

while len(accessibleRolls) > 0:
    removeAccessibleRolls()
    findAccessibleRolls()

print("Removed rolls:", removedRollsCount)

# Removed rolls: 8538 GOOD!