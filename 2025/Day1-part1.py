# open file day1.txt an create a list where each item is a line from the file
import pathlib

with open(pathlib.Path(__file__).parent / "Day1.txt", "r") as f:
    rotations = f.read().strip().split("\n")

positions = [50]
position = positions[-1]
for instructionIndex in range(len(rotations)):
    instruction = rotations[instructionIndex]
    direction = instruction[0]
    distance = int(instruction[1:])
    realDistance = 0-distance if direction == "L" else distance
    absolutePosition = (position + realDistance) % 100
    positions.append(absolutePosition)
    position = positions[-1]

zeroPositions = [x for x in positions if x == 0]
print("Zero positions count:", len(zeroPositions))

# Zero positions count: 1123 GOOD!