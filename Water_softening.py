
print("===== WATER SOFTENING USING LIME-SODA PROCESS =====")

# Input
volume = float(input("Enter volume of water (in litres): "))
calcium = float(input("Enter calcium hardness (mg/L as CaCO3): "))
magnesium = float(input("Enter magnesium hardness (mg/L as CaCO3): "))

# Calculations
lime = (0.74 * calcium) + (1.48 * magnesium)
soda = 1.06 * (calcium + magnesium)

# Total chemical requirement
lime_required = lime * volume / 1000000
soda_required = soda * volume / 1000000

total = lime_required + soda_required

# Output
print("\n----- RESULTS -----")
print("Lime requirement:", round(lime_required, 4), "kg")
print("Soda requirement:", round(soda_required, 4), "kg")
print("Total chemical requirement:", round(total, 4), "kg")
