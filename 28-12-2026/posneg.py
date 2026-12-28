num = input("Please enter your number: ")
num = int(num)

if num % 2 == 0:
	numis = "Even"
elif num % 2 != 0:
	numis = "Odd"

print("Number is: ",numis)