# include file day1-part1.py
import importlib.util, pathlib

path = pathlib.Path(__file__).parent / "Day2-part1.py"
spec = importlib.util.spec_from_file_location("day2_part1", path)
day2_part1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(day2_part1)

program = day2_part1.program

# rearrange the program so that all the 'r' characters are at the beginning (partial distance 6), followed by all the rest in reverse order (partial distance v5,b4,g3,y2,o1)
rearrangedWaypoints = ['r','v','b','g','y','o']
rearrangedProgram = ''.join(sorted(program, key=lambda x: rearrangedWaypoints.index(x)))

print("Distance:", day2_part1.calculate_distance(rearrangedProgram))

# Distance: 5699 Bad!
# Distance: 5713 Good!