
print("===== LUBRICATING OIL PROPERTIES =====")

# Input properties of first lubricant
print("\nEnter details of Lubricant 1")

v40 = float(input("Kinematic viscosity at 40°C: "))
v100 = float(input("Kinematic viscosity at 100°C: "))

flash = float(input("Enter flash point (°C): "))
fire = float(input("Enter fire point (°C): "))

cloud = float(input("Enter cloud point (°C): "))
pour = float(input("Enter pour point (°C): "))

# Viscosity ratio
ratio = v40 / v100

# Approximate educational VI calculation
VI = ((v40 / v100) - 1) * 100

# Display results
print("\n----- RESULTS -----")
print("Viscosity Ratio:", round(ratio, 2))
print("Approximate VI:", round(VI, 2))

if fire > flash:
    print("Fire point is higher than flash point.")
else:
    print("Fire point is not higher than flash point.")

print("Cloud Point:", cloud, "°C")
print("Pour Point:", pour, "°C")


# Comparison of two lubricants
print("\n===== COMPARISON OF TWO LUBRICANTS =====")

print("\nEnter Lubricant 1 VI:", VI)

v40_2 = float(input("Enter Lubricant 2 viscosity at 40°C: "))
v100_2 = float(input("Enter Lubricant 2 viscosity at 100°C: "))

VI2 = ((v40_2 / v100_2) - 1) * 100

print("Lubricant 1 VI:", round(VI, 2))
print("Lubricant 2 VI:", round(VI2, 2))

if VI > VI2:
    print("Lubricant 1 has higher VI.")
elif VI2 > VI:
    print("Lubricant 2 has higher VI.")
else:
    print("Both lubricants have equal VI.")
