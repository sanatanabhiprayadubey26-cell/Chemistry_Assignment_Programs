print("===== BEER-LAMBERT LAW =====")

# Input values
A = float(input("Enter absorbance: "))
epsilon = float(input("Enter molar absorptivity: "))
l = float(input("Enter path length in cm: "))

# Calculate concentration
if epsilon <= 0 or l <= 0 or A < 0:
    print("Please enter valid values.")
else:
    concentration = A / (epsilon * l)

    # Display result
    print("\n----- RESULT -----")
    print("Concentration =", concentration, "mol/L")
