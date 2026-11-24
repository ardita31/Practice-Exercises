# Practice Exercise 
# Processing NumPy Arrays Using For Loops
# Exercise 7.1

# Task 1
import numpy as np 

sales = np.array([
    [[1200, 1500, 1800],   # Store 1, Month 1
     [2000, 2200, 2500]],  # Store 1, Month 2
    [[1400, 1600, 1900],   # Store 2, Month 1
     [2100, 2300, 2600]]   # Store 2, Month 2
])

# Task 2 
print(sales)

# Task 3 
# np.nditer() walks through every element of the array in order, however many dimensions it has. 

for x in np.nditer(sales):
    print(x)

# Task 4 
# If we use For loops, each loop will go one level deeper into the array 

for store in sales:
    for month in sales: 
        for record in month:
            print(record)


# Task 5 
# Use a for loop to calculate the total of all sales records 

total = 0 # placeholder for total 
for x in np.nditer(sales): # stores each number in x 
    total += x # total = total + x 
print(f"Total Sales: ${total:,.2f}")

# Task 6 
# Count number of Sales records and calculate the average 

count = 0 
for x in np.nditer(sales):
    count += 1

avg = total / count
print(f"NUmber of records: {count}")
print(f"Average sales: ${avg:,.2f}")

# Tak 7 
# Identify the highest sales amount 

highest = sales[0][0][0] # store 0, month 0 , record 0 
for x in np.nditer(sales):
    if x > highest: # compares the current number with the highest so far 
        highest = x 
print(f"Highest sales: ${highest:,}")

# Output 
'''
[[[1200 1500 1800]
  [2000 2200 2500]]

 [[1400 1600 1900]
  [2100 2300 2600]]]
1200
1500
1800
2000
2200
2500
1400
1600
1900
2100
2300
2600
[1200 1500 1800]
[2000 2200 2500]
[1400 1600 1900]
[2100 2300 2600]
[1200 1500 1800]
[2000 2200 2500]
[1400 1600 1900]
[2100 2300 2600]
Total Sales: $23,100.00
NUmber of records: 12
Average sales: $1,925.00
Highest sales: $2,600
PS C:\Users\arditamrapshtija\Documents\PracticeExercises\Week-07> 
'''