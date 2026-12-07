
import numpy as np

        #Temperature readings for seven days
temperatures = np.array([28, 32, 35, 30, 26, 38, 33])

        #Calculate temperature statistics
average = np.mean(temperatures)
highest = np.max(temperatures)
lowest = np.min(temperatures)

            #identify hot and cold days
hot_days = np.where(temperatures >= 35)
cold_days = np.where(temperatures <= 28)

            #Calculate temperature variation
variation = np.std(temperatures)

            #display report
print("Weekly Temperatures:", temperatures)
print("Average Temperature:", round(average, 2))
print("Highest Temperature:", highest)
print("Lowest Temperature:", lowest)
print("Hot Day Positions:", hot_days[0] + 1)
print("Cold Day Positions:", cold_days[0] + 1)
print("Temperature Variation:", round(variation, 2))
