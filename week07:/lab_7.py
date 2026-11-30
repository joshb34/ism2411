# --- excersise 1 ---

# define calculate tax function

def calculate_tax(price, rate):
    return price * rate

tax1 = calculate_tax(100, 0.07)

tax2 = calculate_tax(250, 0.08)

print(f"Tax on $100 at 7% is: ${tax1:.2f}")
print(f"Tax on $250 at 8% is: ${tax2:.2f}")

# --- exercise 2 ---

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

price = 200
tiers = ["gold", "silver", "bronze", "none"]

for tier in tiers:
    print(f"{tier}: ${apply_discount(price, tier):.2f}")


# ----- excercise 3 -----
discounted = apply_discount(200, "gold")
tax = calculate_tax(discounted, 0.07)
after_tax = discounted + tax
print(f"After gold discount: ${after_tax:.2f}")
print(f"After tax: ${after_tax:.2f}")




def final_price(price, tier, tax_rate):
    discounted = apply_discount(price, tier)
    tax = calculate_tax(discounted, tax_rate)
    return discounted + tax

print(f"Final price: ${final_price(200, 'gold', 0.07):.2f}")



#----- excersise 4 -----

orders = [(200, "gold"), (150, "silver"), (80, "bronze"), (50, "none")]

for price, tier in orders:
    final = final_price(price, tier, 0.07)
    print(f"Order: ${price:.2f}, Tier: {tier}, Final Price: ${final:.2f}")