# question
'''
Write a program that asks the user to enter his or her name. The program should
respond with a message that says hello to the user, using his or her name.
'''

def greet():
    name = input("Enter your name: ")
    return f"Hello {name}"

print(greet())