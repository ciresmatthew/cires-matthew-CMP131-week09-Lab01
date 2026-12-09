
# Matthew Cires
# CMP 131
# Week 8
# Lab 1
# Celsius Temperature Table
# December 9, 2026

# Convert Fahrenheit to Celsius and return result
def celsius(fahrenheit):
    temperature = (5 / 9) * (fahrenheit - 32)
    return temperature


# Main function
def main():
    print("--------------------------------")
    print("Celsius Temperature Table")
    print("--------------------------------")
    print("Fahrenheit     Celsius")
    print("--------------------------------")

    # Loop through temperatures 0 to 20
    for fahrenheit in range(0, 21):

        # Call function and store returned value
        temperature = celsius(fahrenheit)

        # Display temperatures
        print(f"{fahrenheit:<15}{temperature:.2f}")


main()
