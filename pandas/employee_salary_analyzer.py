import pandas as pd

            # Create employee information
data = {
    "Name": ["James", "Grace", "Michael", "Blessing", "Daniel"],
    "Department": ["IT", "HR", "IT", "Finance", "Finance"],
    "Salary": [250000, 180000, 350000, 300000, 200000]
}

#Create a DataFrame
df = pd.DataFrame(data)

#Calculate average salary
average_salary = df["Salary"].mean()

    #Filter employees earning above 200,000
high_earners = df[df["Salary"] > 200000]

#Sort employees by salary from highest to lowest
sorted_employees = df.sort_values(
    by="Salary",
    ascending=False
)

#Display results
print("Employee Information:")
print(df)

print("\nAverage Salary:", average_salary)

print("\nEmployees Earning Above 200,000:")
print(high_earners)

print("\nSalary Ranking:")
print(sorted_employees)