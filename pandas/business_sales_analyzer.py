import pandas as pd

# Create business sales data
data = {
    "Product": ["Laptop", "Phone", "Tablet", "Keyboard", "Mouse"],
    "Quantity": [5, 10, 8, 15, 20],
    "Price": [500000, 250000, 150000, 25000, 12000]
}

#Convert data into a DataFrame
df = pd.DataFrame(data)

#Calculate total revenue for each product
df["Revenue"] = df["Quantity"] * df["Price"]

            #Calculate total business revenue
total_revenue = df["Revenue"].sum()

        #Calculate average revenue per product
average_revenue = df["Revenue"].mean()

        #Identify the product with the highest revenue
best_product = df.loc[df["Revenue"].idxmax()]

        #Display the report
print(df)

print("\nTotal Revenue:", total_revenue)
print("Average Revenue:", average_revenue)

print("\nBest Performing Product:")
print(best_product)