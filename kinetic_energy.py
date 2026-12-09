
# Matthew Cires
# CMP 131
# Week 8
# Lab 1
# Kinetic Energy
# December 9, 2026

# Calculate and return kinetic energy
def kineticEnergy(mass, velocity):
    energy = 0.5 * mass * velocity ** 2
    return energy


# Main function
def main():
    print("--------------------------------")
    print("Kinetic Energy Calculator")
    print("--------------------------------")

    # Get user input and convert to float
    mass = float(input("Enter mass in kilograms: "))
    velocity = float(input("Enter velocity in m/s: "))

    # Validate input
    if mass < 0 or velocity < 0:
        print("Error: Values cannot be negative.")
    else:
        # Pass arguments and store returned value
        energy = kineticEnergy(mass, velocity)

        # Display results
        print("--------------------------------")
        print("Mass:", mass, "kg")
        print("Velocity:", velocity, "m/s")
        print(f"Kinetic Energy: {energy:.2f} joules")


main()
