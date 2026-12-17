
# Program to calculate total hardness of water using EDTA titration

# Input values
S = float(input("Enter volume of water sample (mL): "))
V = float(input("Enter volume of EDTA consumed (mL): "))
M = float(input("Enter molarity of EDTA: "))

# Calculate hardness
hardness = (V * M * 100000) / S

# Display result
print("Total Hardness of Water =", hardness, "mg/L as CaCO3")

# Display hardness category
if hardness < 60:
    print("Category: Soft Water")
elif hardness < 120:
    print("Category: Moderately Hard Water")
elif hardness < 180:
    print("Category: Hard Water")
else:
    print("Category: Very Hard Water")
