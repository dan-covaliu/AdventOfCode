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

# find the sum of differences corresponding between corresponding elements in those sorted collections
sum_of_differences = sum(abs(a - b) for a, b in zip(numbers1, numbers2))
print("Sum of differences:", sum_of_differences)
# find number of occurences of each element from numbers1 in numbers2, multiply it by the element and sum all those products
occurrences_sum = sum(num * numbers2.count(num) for num in numbers1)
print("Occurrences sum:", occurrences_sum)

# Occurrences sum: 19457120 GOOD!