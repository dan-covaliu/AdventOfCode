# include file day2-part1.py
import importlib.util, pathlib

path = pathlib.Path(__file__).parent / "Day2-part1.py"
spec = importlib.util.spec_from_file_location("day2_part1", path)
day2_part1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(day2_part1)

ranges = day2_part1.day2Data.split(",")
invalidIDs = []
for rangeX in ranges:
    parts = rangeX.split("-")
    start = int(parts[0])
    end = int(parts[1])
    for id in range(start, end + 1):
        lenId = len(str(id))
        for y in range(2, lenId + 1):
            if lenId % y == 0:
                # split id into a list of y equal parts
                partLen = lenId // y
                parts = [str(id)[i * partLen:(i + 1) * partLen] for i in range(y)]
                if all(part == parts[0] for part in parts):
                    invalidIDs.append(id)
                    break

totalInvalidIDs = sum(invalidIDs)
print("Total invalid IDs sum:", totalInvalidIDs)

# Total invalid IDs sum: 31578210022 GOOD!