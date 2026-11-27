with open("2024/Day5.txt", "r") as f:
    day5Data = f.read().strip().split('\n')

# Find a blank line in the data to separate the two parts of the input; everything before is the rules, everything after is the updates
blankLineIndex = day5Data.index('')

rules = day5Data[:blankLineIndex]
updates = day5Data[blankLineIndex + 1:]

# each rule consists of a pageBefore and a pageAfter, separated by "|"
pagesBefore = [rule.split('|')[0] for rule in rules]
pagesAfter = [rule.split('|')[1] for rule in rules]

validUpdates = []

for update in updates:
    updatePages = update.split(',')
    validUpdate = True
    for i in range(len(updatePages) - 1):
        # find a subset of rules that contain updatePages[i] 
        matchingRules = [rule for rule in rules if updatePages[i] in rule.split('|')]
        # apply each matching rule to the update
        for rule in matchingRules:
            pageBefore, pageAfter = rule.split('|')
            if pageBefore in updatePages and pageAfter in updatePages:
                if updatePages.index(pageBefore) > updatePages.index(pageAfter):
                    validUpdate = False
                    break
    if validUpdate:
        validUpdates.append(update)

# find the sum of middle pages in the valid updates
middlePagesSum = 0
for update in validUpdates:
    updatePages = update.split(',')
    length = len(updatePages)
    middlePage = updatePages[length // 2]
    middlePagesSum += int(middlePage)

print("Sum of middle pages in valid updates:", middlePagesSum)

# Sum of middle pages in valid updates: 10885 too high
# Sum of middle pages in valid updates: 4569 Good!