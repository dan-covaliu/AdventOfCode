import pathlib

# read file Day2.txt into ordered list, descending
with open(pathlib.Path(__file__).parent / "Day2.txt", "r") as f:
    program = f.read().strip()


def calculate_distance(program):
    waypoints = ['r','o','y','g','b','v']
    distance = 0
    pointer = waypoints.index('r')
    # for each character in the program, move the pointer and update the distance
    for char in program:
        charPosition = waypoints.index(char)
        if charPosition == pointer:
            distance = distance + 6
        if charPosition > pointer:
            distance = distance + charPosition - pointer
        if charPosition < pointer:
            distance = distance + 6 - (pointer - charPosition)
        pointer = charPosition
    return distance

print("Distance:", calculate_distance(program))

# Distance: 3564 GOOD!