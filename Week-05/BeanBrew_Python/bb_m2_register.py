# Bean & Brew - Week 5, Module 2: Register math
print('Register script ready')

# Task 1.1 Ring up an order 
# 1. Define
latte_price = 4.95
muffin_price = 3.50
lattes = 2
muffins = 1

# 2. Calculate
subtotal = latte_price * lattes + muffin_price * muffins

# 3. Display
print(subtotal)

# Task 1.2 Turn minutes into hours
shift_minutes = 536
print(shift_minutes / 60)
print(shift_minutes // 60)
print(shift_minutes % 60)
print(2 ** 3)
# Payroll needs // and %

# Task 1.3 Predict then run
price = 5.00
discount = 1.00
cups = 3 
total_a = price - discount * cups # the multiplication will run first, so the total will not be correct
total_b = (price - discount) * cups
print(total_a, total_b)

# Task 2.1 Order supplies
import math
cups_needed = 530
sleeve_size = 50
print(cups_needed / sleeve_size)
print(math.ceil(cups_needed / sleeve_size))
print(math.floor(cups_needed / sleeve_size))
print(math.trunc(-2.7), math.floor(-2.7))
# The right answer is math.ceil because if we round down we will be 30 sleeves short.
# .trunc and .floor are different for negative numbers because .trunc just chops the decimals
# which leaves us with 2, whereas .floor rounds down which results in -3 because -3 < -2

# Task 2.2 Add tax and round
TAX_RATE = 0.0625
tax = subtotal * TAX_RATE
print(tax)
print(round(tax, 2))
print(round(3.0, 2))
print(format(3.0, '.2f'))
print(type(format(tax, '.2f')))

# Task 2.3 Keep a running total
till = 200
till += 13.40
till += 4.50
till -= 20 
print(till)

cups_left = 530
cups_left -= 96
print(cups_left)
cups_left //= 50
print(cups_left)

# Task 3.1 Predict, then run
print(5 * '5')
print( 5 * 5)
print(int('5') * 5)
print(int(4.99))

# Task 3.2 Print a receipt
customer = 'Maria'
print(f'Thank you, {customer}!')
print(f'Subtotal: ${subtotal:.2f}')
print(f'Tax:      ${tax:.2f}')
print(f'Total:    ${subtotal + tax:.2f}')

# Task 4.1 Bag the beans
BAG_GRAMS = 340
BAG_PRICE = 14.99
beans_g = 25 * 1000
bags = beans_g // BAG_GRAMS
leftover_g = beans_g % BAG_GRAMS
value = bags * BAG_PRICE
print(f'{bags} bags, {leftover_g} g leftover, worth ${value:,.2f}')

# 1. Total_a was wrong because the program will calculate multiplication first and then subtraction
#  I would rewirite it as (price - discount) * items

# 2. I would use math.ceil instead of round() for any scenario related to inventory. I would use round() when
# I want the closest value, for example how many of an item we sold. 

# 3. Its a good idea to round wiht .2f beacuse round doesnt add a trailing 0. 

# 4. A silent wrong answer is more dangerous because it might be more difficult to spot.
# The program would still run, but the result would be wrong.