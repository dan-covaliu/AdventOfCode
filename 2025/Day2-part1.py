# open file day1.txt an create a list where each item is a line from the file
import pathlib

with open(pathlib.Path(__file__).parent / "Day2.txt", "r") as f:
    day2Data = f.read().strip()

ranges = day2Data.split(",")
invalidIDs = []
for rangeX in ranges:
    parts = rangeX.split("-")
    start = int(parts[0])
    end = int(parts[1])
    for id in range(start, end):
        lenId = len(str(id))
        if lenId % 2 == 0:
            halfLen = lenId // 2
            firstHalf = str(id)[:halfLen]
            secondHalf = str(id)[halfLen:]
            if firstHalf == secondHalf:
                invalidIDs.append(id)

totalInvalidIDs = sum(invalidIDs)
print("Total invalid IDs:", totalInvalidIDs)

# Total invalid IDs: 28846518423 GOOD!