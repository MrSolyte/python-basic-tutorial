import pandas as pd

#Create customer information
data = {
    "Name": ["John", "Mary", "David", "Sarah", "Peter", "Grace"],
    "Age": [25, 35, 42, 29, 50, 31],
    "City": ["Ilorin", "Lagos", "Abuja", "Ilorin", "Lagos", "Abuja"],
    "Spending": [50000, 80000, 120000, 60000, 150000, 90000]
}

        #Create DataFrame
df = pd.DataFrame(data)

    #Display all customers
print("All Customers:")
print(df)

#Find customers older than 30
older_customers = df[df["Age"] > 30]

#Count customers in each city
city_count = df["City"].value_counts()

#Calculate average customer spending
average_spending = df["Spending"].mean()

#Access the first customer's information using iloc
first_customer = df.iloc[0]

#Access a customer's information using the index label
customer_at_index_2 = df.loc[2]

#Display results
print("\nCustomers Older Than 30:")
print(older_customers)

print("\nCustomers Per City:")
print(city_count)

print("\nAverage Spending:", average_spending)

print("\nFirst Customer:")
print(first_customer)

print("\nCustomer at Index Label 2:")
print(customer_at_index_2)