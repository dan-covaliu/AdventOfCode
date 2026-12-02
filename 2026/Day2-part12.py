# include file day1-part1.py
import importlib.util, pathlib

path = pathlib.Path(__file__).parent / "Day2-part1.py"
spec = importlib.util.spec_from_file_location("day2_part1", path)
day2_part1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(day2_part1)

program = day2_part1.program

# rearrange the program so that all the 'r' characters are at the beginning, followed by all the 'o' characters, and so on
rearrangedWaypoints = ['r','v','b','g','y','o']
rearrangedProgram = ''.join(sorted(program, key=lambda x: rearrangedWaypoints.index(x)))

distance = 0
waypoints = ['r','o','y','g','b','v']
pointer = waypoints.index('r')

# for each character in the program, move the pointer and update the distance
for char in rearrangedProgram:
    charPosition = waypoints.index(char)
    if charPosition == pointer:
        distance = distance + 6
    if charPosition > pointer:
        distance = distance + charPosition - pointer
    if charPosition < pointer:
        distance = distance + 6 - (pointer - charPosition)
    pointer = charPosition

print("Distance:", distance)

# Distance: 5699 Bad!
# Distance: 5713 Good!