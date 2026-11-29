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