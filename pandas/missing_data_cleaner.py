import pandas as pd

                #Create a dataset containing missing values
data = {
    "Name": ["John", "Mary", "David", "Sarah", "Peter"],
    "Age": [25, None, 30, 28, None],
    "Salary": [200000, 250000, None, 300000, 180000]
}

            #Create a DataFrame
df = pd.DataFrame(data)

        #Display original dataset
print("Original Dataset:")
print(df)

    #Count missing values in each column
print("\nMissing Values:")
print(df.isnull().sum())

        #Replace missing ages with the average age
df["Age"] = df["Age"].fillna(df["Age"].mean())

        #Replace missing salaries with the average salary
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())

        #Display cleaned dataset
print("\nCleaned Dataset:")
print(df)