# Bean & Brew - Week 5, Module 1
print( 'Python is ready!')
# Task 1.1: Say hello
print('Welcome to Bean & Brew Coffee Co.!')
print("Today's special: Caramel Latte")
print('Stores:', 3)

# Task 1.2: Store the store's facts in variables 
store_name = 'Back Bay'
open_hour = 7
latte_price = 4.95
is_open = True
manager = None
MAX_SEATS = 40

print(store_name, open_hour, latte_price, is_open, manager, MAX_SEATS)

# Task 1.3: Comment your code
# Author: Ardita Mrapshtija
print('Comments are ignored by Python')    # this note is not printed

# Task 1.4: Check the data types
print(type(store_name))
print(type(open_hour))
print(type(latte_price))
print(type(is_open))
print(type(manager))
print(type('7'))

# Task 1.5: Predict, then run
cups_sold = 120
# print('Cups sold today: ' + cups_sold)   # broken:cant add strings with ints
print('Cups sold today: ' + str(cups_sold))
print(cups_sold + cups_sold)
print('120' + '120')

# Task 2.1: Predict, then run
# print(store_nme)    # broken: store_nme is misspelled
print(store_name)

# Task 2.2 (a): Predict, then run
print('Back Bay opens at', open_hour)
# Task 2.2 (b): Predict, then run
print('Line one')
print('Line two')

# Task 2.3: Predict, then run
# qty = int('twelve')    # broken: 'tweleve' is a string, not an int
qty = int('12')
print(qty + 1)

# Task 3.1 (c): valid names
customer_class = 'VIP'
store_2 = 'Kendall Square'
print(customer_class, store_2)

# 1. In Task 2.2 nothing printed because we were missing the end ),meaning
# it's a syntax error. Whereas in Task 1.5, it is able to read line by line
# and it wasn't able to run the type error. 

# 2. The last line tells us what went wrong. The rest tells you where it
# went wrong and how the program got there. 

# 3. '7' is a string, and 7 is an integer. You can only add integers

# 4. Syntax error: Missing colon, unclosed bracket, typo in a keyword
# Indentation error: Extra or missing spaces at the start of the line
# Name error: Using a variable before it's defined, or a typo in its name
# Type error: Adding or Concatenating a string and a number without casting
# Value error: Right type but invalid value