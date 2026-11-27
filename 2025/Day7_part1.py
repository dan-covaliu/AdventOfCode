with open('2025/Day7.txt') as f:
    day7Data = f.read()

# day7Data = '''.......S.......
# ...............
# .......^.......
# ...............
# ......^.^......
# ...............
# .....^.^.^.....
# ...............
# ....^.^...^....
# ...............
# ...^.^...^.^...
# ...............
# ..^...^.....^..
# ...............
# .^.^.^.^.^...^.
# ...............'''

def drawBeam(row, col):
    for r in range(row+1, rows):
        while matrix[r][col] == '.':
            matrix[r][col] = '|'
        if matrix[r][col] == '^':
            if matrix[r][col-1] == '.':
                matrix[r][col-1] = '|'
                drawBeam(r, col-1)
            if matrix[r][col+1] == '.':
                matrix[r][col+1] = '|'
                drawBeam(r, col+1)
            break

def findSplits():
    global splits
    for r in range(rows):
        for c in range(cols):
            if matrix[r][c] == '^' and  matrix[r-1][c] == '|':
                splits += 1

matrix = [list(line) for line in day7Data.split('\n')]
rows = len(matrix)
cols = len(matrix[0])
beamOrigin = matrix[0].index('S')
splits = 0

drawBeam(0, beamOrigin)
findSplits()
print("Number of splits:", splits)

# 1615 GOOD!