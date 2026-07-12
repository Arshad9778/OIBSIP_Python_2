def calculate_bmi():
    print("=== Welcome to the BMI Calculator ===")
    
    # 1. Input Validation for Weight
    while True:
        try:
            weight = float(input("Enter your weight in kg: "))
            if weight <= 0:
                print("❌ Weight must be a positive number. Please try again.")
                continue
            break
        except ValueError:
            print("❌ Invalid input! Please enter a valid number for weight.")

    # 2. Input Validation for Height
    while True:
        try:
            height = float(input("Enter your height in meters (e.g., 1.75): "))
            if height <= 0:
                print("❌ Height must be a positive number. Please try again.")
                continue
            break
        except ValueError:
            print("❌ Invalid input! Please enter a valid number for height.")

    # 3. BMI Calculation Formula: weight / (height^2)
    bmi = weight / (height ** 2)
    
    # 4. Classification into Standard Categories
    if bmi < 18.5:
        category = "Underweight"
    elif 18.5 <= bmi < 24.9:
        category = "Normal weight"
    elif 25.0 <= bmi < 29.9:
        category = "Overweight"
    else:
        category = "Obese"

    # 5. Display the Output (Rounded to 2 decimal places)
    print("\n=== Your Results ===")
    print(f"Your BMI is: {bmi:.2f}")
    print(f"Health Category: {category}")
    print("====================")

if __name__ == "__main__":
    # Loop to allow user to calculate again without restarting the program
    while True:
        calculate_bmi()
        next_calc = input("\nDo you want to calculate another BMI? (yes/no): ").strip().lower()
        if next_calc != 'yes' and next_calc != 'y':
            print("Thank you for using the BMI Calculator! Goodbye.")
            break