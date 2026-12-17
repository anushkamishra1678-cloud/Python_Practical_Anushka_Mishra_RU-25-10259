
# Name: Anushka Mishra
# ERP ID: RU-25-10259
# Unit: 4
# Question Number: 4.3

import numpy as np

# Create 120 random values
data = np.random.randint(10, 100, 120)
matrix = data.reshape(30, 4)

print("30 Days Sales Matrix:\n", matrix)

# Weekly view
weekly = matrix.reshape(3, 10, 4)
print("\nWeekly View:\n", weekly)

# Row-wise statistics
print("\nDaily Sum:", np.sum(matrix, axis=1))
print("Daily Mean:", np.mean(matrix, axis=1))
print("Daily Standard Deviation:", np.std(matrix, axis=1))
print("Daily Maximum Position:", np.argmax(matrix, axis=1))

# Column-wise statistics
print("\nStore-wise Sum:", np.sum(matrix, axis=0))
print("Store-wise Mean:", np.mean(matrix, axis=0))
print("Store-wise Standard Deviation:", np.std(matrix, axis=0))
print("Store-wise Maximum Day:", np.argmax(matrix, axis=0))

# Extract specific week and store
print("\nSecond Week:\n", weekly[1])
print("Third Store Data:", matrix[:, 2])

# Boolean indexing for outliers
limit = np.percentile(matrix, 90)
outliers = matrix[matrix > limit]
print("\n90th Percentile:", limit)
print("Outliers:", outliers)

# Broadcasting: calculate percentage share
store_totals = np.sum(matrix, axis=0)
total = np.sum(store_totals)
share = (store_totals / total) * 100
print("\nStore Percentage Share:", share)

# Broadcasting: apply 10% tax
taxed = matrix * 1.10
print("\nSales After 10% Tax:\n", taxed)

# Replace invalid values using masked median
matrix = matrix.astype(float)
matrix[0, 0] = np.nan
matrix[1, 1] = np.nan

masked = np.ma.masked_invalid(matrix)
medians = np.ma.median(masked, axis=0).filled(0)
cleaned = np.where(np.isnan(matrix), medians, matrix)

print("\nColumn Medians:", medians)
print("Cleaned Matrix:\n", cleaned)
