## day5_part1.py  
with open('2025/Day5.txt') as f:  
    day5TestData = f.read().strip().split('\n')  
# day5TestData = '''10-14  
#  
16-20  
#  
3-5  
#  
70-75  
61-70  
#  
41-46  
#  
12-18  
#  
41-80  
#  
1  
#  
5  
# 8  
#  
11  
# 17  
# 32'"' .split(" \n')  
blankLineAt - day5TestData.index('")  
ranges - [(int(line.split('-')[®]), int(line.split('-')[1])) for line in day5TestData[:blankLineAt]] ranges.sort ()  
freshIngredients = e  
for ingredient in day5TestData[blankLineAt+1:]:  
ingredientNum = int (ingredient)  
for r in ranges:  
if r[0] <- ingredientNum <= r[1]:  
freshIngredients += 1 break  
print( "Fresh ingredients:", freshIngredients)  
# 674 GOOD!  
#  
==c=  
=-E==  
allFreshIngredients = ranges[e][1] - ranges[0][®] + 1  
maxEnd = ranges[0][1]  
for i in range(1, len(ranges)) : if ranges[i][1] > maxEnd:  
if ranges[i][0] ‹- ranges[i-1][1]:  
allFreshIngredients = allFreshIngredients + ranges[1J[1] - ranges[i-1][1]  
else:  
allFreshIngredients = allFreshIngredients + ranges[i][1] - ranges[i][®] + 1  
maxEnd = ranges[i][1]  
print("All fresh ingredients:"  
, allfreshingredients)  
# 342572021918433 too low  
# 352743972082797 too high  
