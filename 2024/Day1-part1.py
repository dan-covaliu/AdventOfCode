# read from Day1.txt and create 2 number collections that can be ordered ascending; first array, numbers1, corresponds to the first column in the file, second array numbers2 corresponds to the second column in the file
with open("2024/Day1.txt", "r") as f:
    lines = f.readlines()

numbers1 = []
numbers2 = []

for line in lines:
    num1, num2 = map(int, line.split())
    numbers1.append(num1)
    numbers2.append(num2)

numbers1.sort()
numbers2.sort()

# find the absolute differences between the elements with the same index in the two sorted collections and sum them up
sum_of_differences = sum(abs(a - b) for a, b in zip(numbers1, numbers2))
print("Sum of differences:", sum_of_differences)

# Sum of differences: 2264607 GOOD!