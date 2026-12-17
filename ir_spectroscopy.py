print("===== IR SPECTROSCOPY =====")

# Input wavelength
wavelength = float(input("Enter wavelength in micrometres: "))

# Speed of light
c = 3 * 10**8

if wavelength <= 0:
    print("Please enter a positive wavelength.")

else:
    # Convert micrometre into metre
    wavelength_m = wavelength * 10**-6

    # Convert micrometre into centimetre
    wavelength_cm = wavelength * 10**-4

    # Calculate frequency
    frequency = c / wavelength_m

    # Calculate wavenumber
    wavenumber = 1 / wavelength_cm

    # Display results
    print("\n----- RESULTS -----")
    print("Frequency =", frequency, "Hz")
    print("Wavenumber =", wavenumber, "cm^-1")
