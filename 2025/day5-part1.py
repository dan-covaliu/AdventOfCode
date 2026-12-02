# open file day5.txt an create a list where each item is a line from the file
import pathlib

with open(pathlib.Path(__file__).parent / "Day5.txt", "r") as f:
    day5Data = f.read().strip().split("\n")

blankLineAt = day5Data.index('')
ranges = [(int(line.split('-')[0]), int(line.split('-')[1])) for line in day5Data[:blankLineAt]]
ranges.sort ()

freshIngredients = 0  
for ingredient in day5Data[blankLineAt+1:]:  
    ingredientNum = int(ingredient)
    for r in ranges:  
        if r[0] <= ingredientNum <= r[1]:
            freshIngredients += 1
            break

print( "Fresh ingredients:", freshIngredients)  

# Fresh ingredients: 674 GOOD!