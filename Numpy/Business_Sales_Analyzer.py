
import numpy as np

    # Sales recorded over seven days
sales = np.array([15000, 22000, 18000, 30000, 25000, 40000, 35000])

            # Calculate business statistics
total_sales = np.sum(sales)
average_sales = np.mean(sales)
highest_sales = np.max(sales)

                    #Find the day with the highest sales
best_day = np.argmax(sales) + 1

            #Identify days with sales above 25000
good_sales = sales[sales > 25000]

            #Display report
print("Daily Sales:", sales)
print("Total Sales: ₦", total_sales)
print("Average Sales: ₦", average_sales)
print("Highest Sales: ₦", highest_sales)
print("Best Sales Day: Day", best_day)
print("Sales Above ₦25,000:", good_sales)
