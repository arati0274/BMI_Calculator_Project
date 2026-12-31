
# ==========================================
# PROJECT: BMI CALCULATOR
# LEVEL: BEGINNER
# LANGUAGE: PYTHON
# ==========================================

def calculate_bmi(weight, height):
    """Calculate BMI using weight and height."""
    bmi = weight / (height * height)
    return bmi


def get_category(bmi):
    """Adult BMI categories (20 years and above)."""

    if bmi < 18.5:
        return "Underweight"

    elif bmi < 25:
        return "Normal"

    elif bmi < 30:
        return "Overweight"

    else:
        return "Obese"


def main():

    print("=" * 40)
    print("       BMI CALCULATOR")
    print("=" * 40)

    try:
        age = int(input("Enter your age: "))

        if age <= 0:
            print("Error: Age must be positive.")
            return

        weight = float(input("Enter weight in kg: "))

        if weight <= 0:
            print("Error: Weight must be positive.")
            return

        height = float(input("Enter height in meters: "))

        if height <= 0:
            print("Error: Height must be positive.")
            return

        bmi = calculate_bmi(weight, height)

        print("\n" + "=" * 40)
        print("          BMI RESULT")
        print("=" * 40)

        print(f"Your BMI Value: {bmi:.2f}")

        if age < 20:
            print("Category: Not classified")
            print("Age-specific BMI assessment is needed.")

        else:
            category = get_category(bmi)
            print(f"Category: {category}")

        print("=" * 40)

    except ValueError:
        print("Error: Please enter valid numeric values.")

    except ZeroDivisionError:
        print("Error: Height cannot be zero.")


# Start the program
if __name__ == "__main__":
    main()
