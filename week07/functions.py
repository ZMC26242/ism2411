#---Self-Assessment questions---
#1. The first error I noticed was the IndexError: list index out of range. I found this error by running the code and seeing the error message in the console. I fixed it by changing the while loop condition from i <= len(sales) to i < len(sales).
#  My debugging instincts are probably average or underaverage. I was able to find it easy enough but I give the credit to VS code, not my inherent skills.
#2. apply_discount(price, tier) is a function that takes in a price and a tier (gold, silver, bronze, or none) and returns the discounted price based on the tier. The function uses if-elif-else statements to determine the discount rate based on the tier and applies it to the price. 
# I would say a colleague should be able to use it without reading the body.
#3. I did in fact use AI for excercise 5 as instructed. The AI gave me a description of what the error meant and I went from there.

# --- Excercise 1 ---
def calculate_tax(price, rate):
    return price * rate

#calling the function

tax1 = calculate_tax(100, 0.07)
tax2 = calculate_tax(250, 0.08)

print(f"Tax on $100 at 7%: $({tax1:.2f})")  # 7.00
print(f"Tax on $250 at 8%: $({tax2:.2f})")  #20.00

# --- Excercise 2 ---
def apply_discount(price, tier):
    if tier == "gold":
        return price * 0.85
    elif tier == "silver":
        return price * 0.90
    elif tier == "bronze":
        return price * 0.95
    else:
        return price 

#calling the function

price= 200
tiers = ["gold", "silver", "bronze", "none"]
for tier in tiers:
    print(f"{tier}: ${apply_discount(price, tier):.2f}")

# --- Excercise 3 ---

# Write it out manually first, then refactor it into a function

discounted = apply_discount(200, "gold")
tax = calculate_tax(discounted, 0.07)
after_tax = discounted + tax
print(f"After gold discount: ${discounted:.2f}")
print(f"After Tax: ${after_tax:.2f}")

# Refactor into a function

def final_price(price, tier, tax_rate):
    discounted = apply_discount(price, tier)
    tax = calculate_tax(discounted, tax_rate)
    return discounted + tax


print(f"Final price: ${final_price(200, 'gold', 0.07):.2f}")

# --- Excercise 4 ---

orders = [(200, "gold"), (150, "silver"), (80, "bronze"), (500, "none")]
for price, tier in orders:
    total = final_price(price, tier, 0.07)
    print(f"Price: ${price}, Tier: {tier}, Final: ${total:.2f}")

#--- Excercise 5 ---
# broken_sales.py - trace and diagnose before fixing anything.
sales = [120, 80, 250, 175, 90]

total = 0
for sale in sales:
    total = sale
print(f"Total: ${total}")

count = 0
for sale in sales:
    count += 1
print(f"Count: {count}")

i = 0
while i < len(sales):
    print(sales[i])
    i += 1

# The bug that the AI gave me at first gave an ampersand error, but I couldn't find the innapropriate & symbol. I ran it again and it dissapeared after a few runs.
# Throughout the debugging process, the print(sales[i]) statement was bringing an IndexError: list index out of range
# I thought I would have to change the inside of the print statement some how but it ended up being the line above it that was the problem.
# The error actually came from the i<= len(sales) statement, which was changed to i < len(sales) and the error was fixed.

# --- Excercise 6 ---
x = 100 # apple # Global

def double_it():
    global x 
    # 999 # another apple (not the same apple as above)
    return x * 2

print(x)
print(double_it(x))
print(x)
