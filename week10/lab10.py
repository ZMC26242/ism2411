# Module 10 Lab
# Reflection Question 1:
# The most surprising thing about Python lists was how easily
# they can be modified without having to recreate the entire list.
# I also found negative indexing and slicing interesting because
# they allow me to access multiple items without manually
# identifying each position.

# Reflection Question 2:
# When I worked at Hungry Howie's, keeping track of inventory
# was an important part of daily operations. A Python list
# could have saved time by allowing me to store inventory
# quantities, automatically identify items that needed restocking,
# and calculate totals without manually updating Excel formulas. 
# Of course, that would have been a little overboard for me since I was just a pizza 
# cutter, not a manager, and my responsibility when it came to inventory was minimal.
# Exercise 1 - Build the list

inventory = ["pen", "notebook", "stapler", "tape", "marker"]

print(inventory)
print(len(inventory))
# Exercise 2 - Index practice

print(inventory[0])
print(inventory[-1])
print(inventory[len(inventory) // 2])
# Exercise 3 - Slicing

print(inventory[:3])
print(inventory[-2:])
print(inventory[::2])
# Exercise 4 - Modify

inventory.append("envelope")
print(inventory)

inventory.remove("tape")
print(inventory)

inventory.sort()
print(inventory)
# Exercise 5 - Tuple comparison

coords = (40.7128, -74.0060)

try:
    coords[0] = 99
except TypeError:
    print("Tuples are immutable, making them useful for storing coordinates that should not change.")

print(coords)
# Exercise 6 - Average of a list of sales

sales = [100, 250, 75, 480, 200]

total = sum(sales)
count = len(sales)
average = total / count

print("Total:", total)
print("Count:", count)
print("Average:", average)
print("Best:", max(sales))
print("Worst:", min(sales))
# Exercise 7 - Accumulator pattern

prices = [9.99, 14.99, 4.99, 24.99, 1.99]
discounted = []

for price in prices:
    discounted.append(round(price * 0.90, 2))

print("Original:", prices)
print("Discounted:", discounted)
# Exercise 8 - Filter above threshold

sales = [340, 127, 589, 204, 467, 88, 731, 315, 62, 490]
high_sales = []

for sale in sales:
    if sale > 300:
        high_sales.append(sale)

print(high_sales)
print("Count:", len(high_sales))
print("Avg:", round(sum(high_sales) / len(high_sales), 2))