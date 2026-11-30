#1 The most surprising thing was that Python starts counting list positions at 0. I expected the first item to be at position 1.
#2  In my business incubator class, we created an imaginary startup and created a product called FrostFix. A Python list could have helped us track supply costs and calculate the total and average.


inventory = ["pen", "notebook", "stapler", "tape", "marker"]
print(inventory)
print(len(inventory))
middle = len(inventory) // 2

# Positive indices
print(inventory[0])
print(inventory[len(inventory) - 1])
print(inventory[middle])

# Negative indices
print(inventory[-len(inventory)])
print(inventory[-1])
print(inventory[middle - len(inventory)])

#Slicing

print(inventory[:3])
print(inventory[-2:])
print(inventory[::2])

#Modify 
inventory.append("envelope")
print(inventory)

inventory.remove("tape")
print(inventory)

inventory.sort()
print(inventory)

# TypeError: tuples cannot be changed
coords = (40.7128, -74.0060)
try:
    coords[0] = 99
except TypeError:
    print("Tuples cannot be changed, which helps keep coordinates fixed.")

print(coords)

#Average of a list of sales
sales = [100, 250, 75, 480, 200]

print("Total:", sum(sales))
print("Count:", len(sales))
print("Average:", sum(sales) / len(sales))
print("Best day:", max(sales))
print("Worst day:", min(sales))

#Accumulator pattern
prices = [9.99, 14.99, 4.99, 24.99, 1.99]
discounted = []

for price in prices:
    discounted.append(round(price * 0.90, 2))

print("Original:", prices)
print("Discounted:", discounted)

#Filter above threshold
sales = [340, 127, 589, 204, 467, 88, 731, 315, 62, 490]
high_sales = []

for sale in sales:
    if sale > 300:
        high_sales.append(sale)

print("High sales:", high_sales)
print("Count:", len(high_sales))
print("Average:", sum(high_sales) / len(high_sales))
