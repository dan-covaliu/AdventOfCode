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
        distance = distance + charPosition - pointer
        distance = distance + len(waypoints) if charPosition <= pointer else distance
        pointer = charPosition
    return distance

print("Distance:", calculate_distance(program))

# Distance: 3564 GOOD!