'''
In this exercise, you will create a program that begins by reading a measurement
in feet from the user. Then your program should display the equivalent distance in
inches, yards and miles. Use the Internet to look up the necessary conversion factors
if you don’t have them memorized.
'''
length = float(input("Enter the lenght in feet: "))
print(f"The measurement iss {round(length*12.0,2)} inches")
print(f"The measurement iss {round(length/3.0,2)} yards")
print(f"The measurement iss {round(length/5280.0,2)} miles")