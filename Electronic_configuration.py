
print("===== ELECTRONIC CONFIGURATION =====")

# Accept atomic number
Z = int(input("Enter atomic number (1-20): "))

# First 20 elements
elements = [
    "H", "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne",
    "Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar", "K", "Ca"
]

# Orbital filling order
orbitals = [
    ("1s", 2), ("2s", 2), ("2p", 6),
    ("3s", 2), ("3p", 6), ("4s", 2)
]

if Z < 1 or Z > 20:
    print("Please enter atomic number between 1 and 20.")

else:
    remaining = Z
    config = []

    for orbital, capacity in orbitals:
        if remaining > 0:
            electrons = min(remaining, capacity)
            config.append(orbital + str(electrons))
            remaining -= electrons

    print("\nElectronic Configuration:")
    print(" ".join(config))

    # Calculate period
    if Z <= 2:
        period = 1
    elif Z <= 10:
        period = 2
    elif Z <= 18:
        period = 3
    else:
        period = 4

    # Calculate block
    if Z <= 2:
        block = "s"
    elif Z <= 4:
        block = "s"
    elif Z <= 10:
        block = "p"
    elif Z <= 12:
        block = "s"
    elif Z <= 18:
        block = "p"
    else:
        block = "s"

    # Valence electrons
    valence = Z
    if Z > 2:
        valence = Z - (2 if Z <= 10 else
                       10 if Z <= 18 else 18)

    # Classification
    if Z == 2 or Z in [10, 18]:
        category = "Representative element (Noble gas)"
    elif block == "s" or block == "p":
        category = "Representative element"
    else:
        category = "Transition element"

    print("Period:", period)
    print("Block:", block, "- block")
    print("Valence electrons:", valence)
    print("Classification:", category)
