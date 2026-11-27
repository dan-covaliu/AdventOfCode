with open("2024/Day5.txt", "r") as f:
    day5Data = f.read().strip().split('\n')

# Find a blank line in the data to separate the two parts of the input; everything before is the rules, everything after is the updates
blankLineIndex = day5Data.index('')

rules = day5Data[:blankLineIndex]
updates = day5Data[blankLineIndex + 1:]

# each rule consists of a pageBefore and a pageAfter, separated by "|"
pagesBefore = [rule.split('|')[0] for rule in rules]
pagesAfter = [rule.split('|')[1] for rule in rules]

invalidUpdates = []

for update in updates:
    updatePages = update.split(',')
    isInvalid = False
    for i in range(len(updatePages) - 1):
        # find a subset of rules that contain updatePages[i] 
        matchingRules = [rule for rule in rules if updatePages[i] in rule.split('|')]
        # apply each matching rule to the update
        for rule in matchingRules:
            pageBefore, pageAfter = rule.split('|')
            if pageBefore in updatePages and pageAfter in updatePages:
                if updatePages.index(pageBefore) > updatePages.index(pageAfter):
                    isInvalid = True
                    break
        if isInvalid:
            invalidUpdates.append(update)
            break

reorderedUpdates = []
# for each invalid update, find a subset of rules that contain all the pages in the update.
for update in invalidUpdates:
    updatePages = update.split(',')
    matchingRules = [rule for rule in rules if all(page in rule.split('|') for page in updatePages)]
    # reorder pages in the update so that all matching rules are satisfied
    for rule in matchingRules:
        pageBefore, pageAfter = rule.split('|')
        if pageBefore in updatePages and pageAfter in updatePages:
            if updatePages.index(pageBefore) > updatePages.index(pageAfter):
                # reorder the pages in the update so that pageBefore comes before pageAfter
                updatePages.remove(pageBefore)
                updatePages.insert(updatePages.index(pageAfter), pageBefore)
    reorderedUpdates.append(','.join(updatePages))



# find the sum of middle pages in the reordered updates
middlePagesSum = 0
for update in reorderedUpdates:
    updatePages = update.split(',')
    length = len(updatePages)
    middlePage = updatePages[length // 2]
    middlePagesSum += int(middlePage)

print("Sum of middle pages in reordered updates:", middlePagesSum)

# Sum of middle pages in reordered updates: 87597 Too high!
# Sum of middle pages in reordered updates: 6316  Too low!