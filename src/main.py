from datetime import date
from utils import add, subtract, multiply, safe_divide

print("Name: Md Mahamudul Hasan")
print("Today's Date:", date.today())

try:
    a = 10
    b = 5

    print("Addition:", add(a, b))
    print("Subtraction:", subtract(a, b))
    print("Multiplication:", multiply(a, b))
    print("Division:", safe_divide(a, b))

    print("\nCalculator operations completed successfully.")

except ValueError as error:
    print("Error:", error)