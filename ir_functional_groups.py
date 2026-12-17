print("===== IR FUNCTIONAL GROUP IDENTIFICATION =====")

# Dictionary of functional groups
groups = {
    "C=O (Carbonyl)": (1680, 1720),
    "O-H (Hydroxyl)": (3200, 3600),
    "C-H (Alkane)": (2850, 3000)
}

while True:
    print("\n----- MENU -----")
    print("1. Identify Functional Group")
    print("2. Display All Functional Groups")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        peak = float(input("Enter IR peak value (cm^-1): "))

        found = False

        for group, frequency in groups.items():
            if frequency[0] <= peak <= frequency[1]:
                print("Probable Functional Group:", group)
                found = True

        if not found:
            print("No matching functional group found.")

    elif choice == 2:
        print("\nFunctional Groups and IR Ranges:")

        for group, frequency in groups.items():
            print(group, ":", frequency, "cm^-1")

    elif choice == 3:
        print("Thank you!")
        break

    else:
        print("Invalid choice! Please try again.")
