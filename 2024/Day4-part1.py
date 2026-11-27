with open("2024/Day4.txt", "r") as f:
    day4Data = f.read().strip()

xmasList=set()
directions = ['N', 'NE', 'E', 'SE', 'S', 'SW', 'W', 'NW']

def checkForWord(x, y, direction):
    try:
        if x<0 or y<0:
            return False
        if (direction == 'N' and x>=0 and y>=0 and matrix[x][y] == 'X'
            and x>=1 and y>=0 and matrix[x-1][y] == 'M'
            and x>=2 and y>=0 and matrix[x-2][y] == 'A'
            and x>=3 and y>=0 and matrix[x-3][y] == 'S'):
            return True
        if (direction == 'NE' and x>=0 and y>=0 and matrix[x][y] == 'X'
            and x>=1 and y+1>=0 and matrix[x-1][y+1] == 'M'
            and x>=2 and y+2>=0 and matrix[x-2][y+2] == 'A'
            and x>=3 and y+3>=0 and matrix[x-3][y+3] == 'S'):
            return True
        if (direction == 'E' and x>=0 and y>=0 and matrix[x][y] == 'X'
            and x>=0 and y+1>=0 and matrix[x][y+1] == 'M'
            and x>=0 and y+2>=0 and matrix[x][y+2] == 'A'
            and x>=0 and y+3>=0 and matrix[x][y+3] == 'S'):
            return True
        if (direction == 'SE' and x>=0 and y>=0 and matrix[x][y] == 'X'
            and x+1>=0 and y+1>=0 and matrix[x+1][y+1] == 'M'
            and x+2>=0 and y+2>=0 and matrix[x+2][y+2] == 'A'
            and x+3>=0 and y+3>=0 and matrix[x+3][y+3] == 'S'):
            return True
        if (direction == 'S' and x>=0 and y>=0 and matrix[x][y] == 'X'
            and x+1>=0 and y>=0 and matrix[x+1][y] == 'M'
            and x+2>=0 and y>=0 and matrix[x+2][y] == 'A'
            and x+3>=0 and y>=0 and matrix[x+3][y] == 'S'):
            return True
        if (direction == 'SW' and x>=0 and y>=0 and matrix[x][y] == 'X'
            and x+1>=0 and y-1>=0 and matrix[x+1][y-1] == 'M'
            and x+2>=0 and y-2>=0 and matrix[x+2][y-2] == 'A'
            and x+3>=0 and y-3>=0 and matrix[x+3][y-3] == 'S'):
            return True
        if (direction == 'W' and x>=0 and y>=0 and matrix[x][y] == 'X'
            and x>=0 and y-1>=0 and matrix[x][y-1] == 'M'
            and x>=0 and y-2>=0 and matrix[x][y-2] == 'A'
            and x>=0 and y-3>=0 and matrix[x][y-3] == 'S'):
            return True
        if (direction == 'NW' and x>=0 and y>=0 and matrix[x][y] == 'X'
            and x-1>=0 and y-1>=0 and matrix[x-1][y-1] == 'M'
            and x-2>=0 and y-2>=0 and matrix[x-2][y-2] == 'A'
            and x-3>=0 and y-3>=0 and matrix[x-3][y-3] == 'S'):
            return True
        return False
    except IndexError:
        return False

def addToXmasList(char, x, y):
    # 'X'
    if char == 'X' and checkForWord(x, y, 'N'):
        xmasList.add(((x, y), 'N'))
    if char == 'X' and checkForWord(x, y, 'NE'):
        xmasList.add(((x, y), 'NE'))
    if char == 'X' and checkForWord(x, y, 'E'):
        xmasList.add(((x, y), 'E'))
    if char == 'X' and checkForWord(x, y, 'SE'):
        xmasList.add(((x, y), 'SE'))
    if char == 'X' and checkForWord(x, y, 'S'):
        xmasList.add(((x, y), 'S'))
    if char == 'X' and checkForWord(x, y, 'SW'):
        xmasList.add(((x, y), 'SW'))
    if char == 'X' and checkForWord(x, y, 'W'):
        xmasList.add(((x, y), 'W'))
    if char == 'X' and checkForWord(x, y, 'NW'):
        xmasList.add(((x, y), 'NW'))
    # 'M'
    if char == 'M' and checkForWord(x+1, y, 'N'):
        xmasList.add(((x+1, y), 'N'))
    if char == 'M' and checkForWord(x+1, y-1, 'NE'):
        xmasList.add(((x+1, y-1), 'NE'))
    if char == 'M' and checkForWord(x, y-1, 'E'):
        xmasList.add(((x, y-1), 'E'))
    if char == 'M' and checkForWord(x-1, y-1, 'SE'):
        xmasList.add(((x-1, y-1), 'SE'))
    if char == 'M' and checkForWord(x-1, y, 'S'):
        xmasList.add(((x-1, y), 'S'))
    if char == 'M' and checkForWord(x-1, y+1, 'SW'):
        xmasList.add(((x-1, y+1), 'SW'))
    if char == 'M' and checkForWord(x, y+1, 'W'):
        xmasList.add(((x, y+1), 'W'))
    if char == 'M' and checkForWord(x+1, y+1, 'NW'):
        xmasList.add(((x+1, y+1), 'NW'))
    # 'A'
    if char == 'A' and checkForWord(x+2, y, 'N'):
        xmasList.add(((x+2, y), 'N'))
    if char == 'A' and checkForWord(x+2, y-2, 'NE'):
        xmasList.add(((x+2, y-2), 'NE'))
    if char == 'A' and checkForWord(x, y-2, 'E'):
        xmasList.add(((x, y-2), 'E'))
    if char == 'A' and checkForWord(x-2, y-2, 'SE'):
        xmasList.add(((x-2, y-2), 'SE'))
    if char == 'A' and checkForWord(x-2, y, 'S'):
        xmasList.add(((x-2, y), 'S'))
    if char == 'A' and checkForWord(x-2, y+2, 'SW'):
        xmasList.add(((x-2, y+2), 'SW'))
    if char == 'A' and checkForWord(x, y+2, 'W'):
        xmasList.add(((x, y+2), 'W'))
    if char == 'A' and checkForWord(x+2, y+2, 'NW'):
        xmasList.add(((x+2, y+2), 'NW'))
    # 'S'
    if char == 'S' and checkForWord(x+3, y, 'N'):
        xmasList.add(((x+3, y), 'N'))
    if char == 'S' and checkForWord(x+3, y-3, 'NE'):
        xmasList.add(((x+3, y-3), 'NE'))
    if char == 'S' and checkForWord(x, y-3, 'E'):
        xmasList.add(((x, y-3), 'E'))
    if char == 'S' and checkForWord(x-3, y-3, 'SE'):
        xmasList.add(((x-3, y-3), 'SE'))
    if char == 'S' and checkForWord(x-3, y, 'S'):
        xmasList.add(((x-3, y), 'S'))
    if char == 'S' and checkForWord(x-3, y+3, 'SW'):
        xmasList.add(((x-3, y+3), 'SW'))
    if char == 'S' and checkForWord(x, y+3, 'W'):
        xmasList.add(((x, y+3), 'W'))
    if char == 'S' and checkForWord(x+3, y+3, 'NW'):
        xmasList.add(((x+3, y+3), 'NW'))

matrix = [list(line) for line in day4Data.split('\n')]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        addToXmasList(matrix[i][j], i, j)

print("Number of times XMAS found: ", len(xmasList))

# Number of times XMAS found:  2434 GOOD!