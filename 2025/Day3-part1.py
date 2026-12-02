# open file day3.txt an create a list where each item is a line from the file
import pathlib

with open(pathlib.Path(__file__).parent / "Day3.txt", "r") as f:
    day3Data = f.read().strip().split("\n")

jolts = []
for batteryBank in day3Data:
    # fiind the first highest digit in each battery string
    firstHighestDigit = [int(digit) for digit in batteryBank[:-1] if (digit == max(batteryBank[:-1]))][0]
    secondHighestDigit = [int(digit) for digit in batteryBank[batteryBank.index(str(firstHighestDigit)) + 1:] if (digit == max(batteryBank[batteryBank.index(str(firstHighestDigit)) + 1:]))][0]
    jolts.append(int(str(firstHighestDigit) + str(secondHighestDigit)))

print("Total jolts:", sum(jolts))

# Total jolts: 16858 GOOD!