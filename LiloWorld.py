print ("Hello, World! \n")

print("Welcome to Lilo World for learning Python! \n")

print ("How many lessons you want to learn for today?")
num_lessons = input ('Please enter the number of lessons you want to learn for today: ')

print()
print ("For your first program in Python, you will be asked to make a weather converter.\n")
print ("Now make me a weather converter that will convert Fahrenheit to Celsius.\n")
print()


fahrenheit = float (input("Enter temperature in Fahrenheit to convert to Celsius: "))
celsius = (fahrenheit - 32) * 5/9
print (f" The temperature in Celsius is: {celsius:.2f} \n")
