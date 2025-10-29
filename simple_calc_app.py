print("Enter first number:")
num1 = float(input())

print("Enter second number:")
num2 = float(input())

print("choose operation:")
print("1. addition (+):")
print("2. Subtraction (-):")
print("3. Multiplication (*):")
print("4. Division (/):")

choice = input("Enter choice (1/2/3/4): ")

if choice =='1' or choice == '+':
	result = num1 + num2
	print("Result:", result)

elif choice == '2' or choice == '-':
	result = num1 - num2
	print("Reslut:", result)

elif choice == '3' or choice == '*':
	reslut = num1 * num2
	print("Result:", result)

elif choice == '4' or choice == '/':
	if num2 != 0:
		result = num1 / num2
		print("Result:", result)

	else:
		print("Error: Division by Zero!")

else:
	print("Invalid Choice")
