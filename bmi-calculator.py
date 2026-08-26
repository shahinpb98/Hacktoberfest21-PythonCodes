def read_positive_float(prompt):
	while True:
		try:
			value = float(input(prompt))
		except ValueError:
			print("Please enter a valid number.")
			continue
		if value <= 0:
			print("Please enter a value greater than zero.")
			continue
		return value


Height=read_positive_float("Enter your height in centimeters: ")
Weight=read_positive_float("Enter your Weight in Kg: ")
Height = Height/100
BMI=Weight/(Height*Height)
print("your Body Mass Index is: ",BMI)
if(BMI>0):
	if(BMI<=16):
		print("you are severely underweight")
	elif(BMI<=18.5):
		print("you are underweight")
	elif(BMI<=25):
		print("you are Healthy")
	elif(BMI<=30):
		print("you are overweight")
	else: print("you are severely overweight")