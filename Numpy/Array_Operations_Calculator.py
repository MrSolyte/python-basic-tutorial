
import numpy as np

#create two arrays
numbers1 = np.array([10, 20, 30, 40, 50])
numbers2 = np.array([2, 4, 6, 8, 10])

#                          Perform calculations
addition = numbers1 + numbers2
multiplication = numbers1 * numbers2
division = numbers1 / numbers2
squares = numbers1 ** 2

# filter numbers greater than 25
filtered = numbers1[numbers1 > 25]

#       display results
print("Addition:", addition)
print("Multiplication:", multiplication)
print("Division:", division)
print("Squares:", squares)
print("Numbers above 25:", filtered)
print("Average:", np.mean(numbers1))
