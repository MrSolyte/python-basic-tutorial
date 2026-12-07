import pandas as pd

            # create student data using a dictionary
data = {
    "Name": ["John", "Mary", "David", "Sarah", "Peter"],
    "Math": [75, 90, 65, 85, 40],
    "English": [80, 85, 70, 90, 45],
    "Science": [70, 95, 60, 80, 50]
}

            #Convert the dictionary into a DataFrame
df = pd.DataFrame(data)

#Calculate each student's average score
df["Average"] = df[["Math", "English", "Science"]].mean(axis=1)

            #Identify students who passed (average >= 50)
df["Status"] = df["Average"].apply(
    lambda score: "Passed" if score >= 50 else "Failed"
)

            #Display the complete student report
print(df)

            #Display the student with the highest average
print("\nBest Student:")
print(df.loc[df["Average"].idxmax()])