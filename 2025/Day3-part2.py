# open file day3.txt an create a list where each item is a line from the file
import pathlib

with open(pathlib.Path(__file__).parent / "Day3.txt", "r") as f:
    day3Data = f.read().strip().split("\n")

def find_highest_digits(batteryBank, startPos, endPos):
    subBarretyBank = batteryBank[startPos:endPos]
    highestDigit = [int(digit) for digit in subBarretyBank if (digit == max(subBarretyBank))][0]
    highestDigitPosition = subBarretyBank.index(str(highestDigit), startPos)
    return (highestDigit, highestDigitPosition)

jolts = []
for batteryBank in day3Data:
    # find the 12 highest digits in batteryBank, in order
    highestDigits = []
    remaining = batteryBank
    for i in range(12):
        digit, pos = find_highest_digits(remaining, 0, len(remaining) - (11-i))
        highestDigits.append(digit)
        remaining = remaining[pos + 1:]

    jolts.append(int("".join(map(str, highestDigits))))

print("Total jolts:", sum(jolts))

# Total jolts: 167549941654721 GOOD!