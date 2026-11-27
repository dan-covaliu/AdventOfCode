# with open('2025/Day7.txt') as f:
#     day7Data = f.read()

day7Data = '''.......S.......
...............
.......^.......
...............
......^.^......
...............
.....^.^.^.....
...............
....^.^...^....
...............
...^.^...^.^...
...............
..^...^.....^..
...............
.^.^.^.^.^...^.
...............'''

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


matrix = [list(line) for line in day7Data.split('\n')]
rows = len(matrix)
cols = len(matrix[0])
beamOrigin = matrix[0].index('S')
splits = 0

drawBeam(0, beamOrigin)
print("matrix after drawing beams:", matrix)

timelines = 0
def findTimeline(row, col):
    global timelines
    if row < 0 or col < 0 or col >= cols:
        return
    if matrix[row][col] == 'S':
        timelines += 1
        return
    if matrix[row][col] == '.':
    if matrix[row][col] == '|':
        findTimeline(row-1, col-1)
        findTimeline(row-1, col)
        findTimeline(row-1, col+1)

for c in range(cols):
    findTimeline(rows - 1, c)

print("Number of timelines:", timelines)