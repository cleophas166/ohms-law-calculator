
while True:  # Loop starts here
    try:
        voltage = float(input("Enter voltage (V): "))
        resistance = float(input("Enter resistance (Ohms): "))

        if resistance == 0:
            print("Error: Resistance cannot be zero\n")
            continue  # Go back to start of loop

        # Calculate current and power
        current = voltage / resistance
        power = voltage * current

        # Print results with 2 decimal places
        print(f"Current (I) = {current:.2f} A")
        print(f"Power (P) = {power:.2f} W\n")

    except ValueError:
        print("Invalid input! Please enter numbers only.\n")
        continue  # Go back to start of loop

    # Ask if the user wants to calculate again
    choice = input("Do you want to calculate again? (y/n): ")
    if choice.lower() != 'y':
        print("Program ended.")
        break
