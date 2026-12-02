# include file day5-part1.py
import importlib.util, pathlib

path = pathlib.Path(__file__).parent / "Day5-part1.py"
spec = importlib.util.spec_from_file_location("day5_part1", path)
day5_part1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(day5_part1)

ranges = day5_part1.ranges

minStart = ranges[0][0]
maxEnd = ranges[0][1]
allFreshIngredients = maxEnd - minStart + 1

for i in range(1, len(ranges)):
    # case 1: new range is completely after current maxEnd
    if ranges[i][0] > maxEnd:
        allFreshIngredients = allFreshIngredients + ranges[i][1] - ranges[i][0] + 1
        maxEnd = ranges[i][1]
    # case 1bis: new range is immediately after current maxEnd
    elif ranges[i][0] == maxEnd:
        allFreshIngredients = allFreshIngredients + ranges[i][1] - ranges[i][0]
        maxEnd = ranges[i][1]
    # case 2: new range is completely before current minStart
    elif ranges[i][1] < minStart:
        allFreshIngredients = allFreshIngredients + ranges[i][1] - ranges[i][0] + 1
        minStart = ranges[i][0]
    # case 2bis: new range is immediately before current minStart
    elif ranges[i][1] == minStart:
        allFreshIngredients = allFreshIngredients + ranges[i][1] - ranges[i][0]
        minStart = ranges[i][0]
    # case 3: minStart is within the new range and maxEnd is beyond the new range
    elif minStart >= ranges[i][0] and maxEnd <= ranges[i][1]:
        allFreshIngredients = minStart - ranges[i][0]
        minStart = ranges[i][0]
    # case 4: minStart is before the new range and maxEnd is within the new range
    elif minStart <= ranges[i][0] and maxEnd <= ranges[i][1]:
        allFreshIngredients = allFreshIngredients + ranges[i][1] - maxEnd
        maxEnd = ranges[i][1]
print("All fresh ingredients:", allFreshIngredients)

# 342572021918433 too Low
# 352743972082797 too high
# All fresh ingredients: 352509891817881 GOOD!