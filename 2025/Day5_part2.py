with open('2025/Day5.txt') as f:
    day5TestData = f.read().strip() .split('\n')

# day5TestData = '''10-14
# 16-20
# 3-5
# 12-18
# 14-14
# 20-25
# 30-40
# 32-32
# 33-34
# 40-40
# 3-3

# 1
# 5
# 8
# 11
# 17
# 32'''. split('\n')

blankLineAt = day5TestData.index('')

ranges = [(int(line.split('-')[0]), int(line.split('-')[1])) for line in day5TestData[:blankLineAt]]
ranges.sort()

freshIngredients = 0
for ingredient in day5TestData[blankLineAt+1:]:
    ingredientNum = int(ingredient)
    for r in ranges:
        if r[0] <= ingredientNum <= r[1]:
            freshIngredients += 1
            break
print ("Fresh ingredients:", freshIngredients)

# 674 GOOD!

#============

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
# 352509891817881 Good!
