"""Calculate and categorize a body mass index."""

from utils.prompts import prompt_float


height = prompt_float(
    "Enter your height in centimeters: ", validate=lambda value: value > 0
)
weight = prompt_float("Enter your Weight in Kg: ", validate=lambda value: value > 0)
height = height / 100
bmi = weight / (height * height)
print("your Body Mass Index is: ", bmi)
if bmi <= 16:
    print("you are severely underweight")
elif bmi <= 18.5:
    print("you are underweight")
elif bmi <= 25:
    print("you are Healthy")
elif bmi <= 30:
    print("you are overweight")
else:
    print("you are severely overweight")
