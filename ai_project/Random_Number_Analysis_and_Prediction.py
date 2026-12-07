
import numpy as np

      #generate 15 random numbers
numbers = np.random.randint(1, 101, size=15)

# Calculate statistics
average = np.mean(numbers)
std_dev = np.std(numbers)

i#dentify numbers above average
above_average = numbers[numbers > average]

                 #sort numbers
sorted_numbers = np.sort(numbers)

#           Generate a random sample of 5 numbers
sample = np.random.choice(numbers, size=5, replace=False)

# Display results
print("Generated Numbers:", numbers)
print("Average:", round(average, 2))
print("Standard Deviation:", round(std_dev, 2))
print("Above Average:", above_average)
print("Sorted Numbers:", sorted_numbers)
print("Random Sample:", sample)
