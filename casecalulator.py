"""Run a simple interactive calculator."""

from utils.arithmetic import format_operation
from utils.prompts import prompt_choice, prompt_float, prompt_yes_no


CHOICE_TO_OPERATION = {
    "1": "add",
    "2": "subtract",
    "3": "multiply",
    "4": "divide",
}
CHOICES = tuple(CHOICE_TO_OPERATION)

print("Select operation.")
print("1.Add")
print("2.Subtract")
print("3.Multiply")
print("4.Divide")

while True:
    choice = prompt_choice("Enter choice(1/2/3/4): ", CHOICES)
    num1 = prompt_float("Enter first number: ")
    num2 = prompt_float("Enter second number: ")
    operation = CHOICE_TO_OPERATION[choice]
    try:
        print(format_operation(operation, num1, num2))
    except ZeroDivisionError:
        print("enter a valid inputs, division by zero is invalid")

    if not prompt_yes_no("Let's do next calculation? (y/n): "):
        break
