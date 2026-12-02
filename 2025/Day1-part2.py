# include file day1-part1.py
import importlib.util, pathlib

path = pathlib.Path(__file__).parent / "Day1-part1.py"
spec = importlib.util.spec_from_file_location("day1_part1", path)
day1_part1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(day1_part1)

rotations = day1_part1.rotations

positions = [50]
position = positions[-1]
zeros = 0
for instructionIndex in range(len(rotations)):
    instruction = rotations[instructionIndex]
    direction = instruction[0]
    distance = int(instruction[1:])
    realDistance = 0-distance if direction == "L" else distance

    if direction == "L":
        if distance >= position:
            if position == 0:
                zeros = zeros + (distance - position) // 100
            elif position > 0:
                zeros = zeros + (distance - position) // 100 + 1
    if direction == "R":
        if distance + position >= 100:
            zeros = zeros + (distance + position) // 100

    absolutePosition = (position + realDistance) % 100
    positions.append(absolutePosition)
    position = positions[-1]

print("Zero positions count:", zeros)

#Zero positions count: 6695 GOOD!
