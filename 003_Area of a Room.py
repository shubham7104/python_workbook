#question
'''
Write a program that asks the user to enter the width and length of a room. Once
the values have been read, your program should compute and display the area of the
room. The length and the width will be entered as floating point numbers. Include
units in your prompt and output message; either feet or meters, depending on which
unit you are more comfortable working with.
'''
import turtle
def area(len,bre):
    area = len * bre
    return f"The Area of the room is {area} square meter. "
def canvas(len,bre):
    
    t.color("blue")
    t.begin_fill()
    t.forward(len)
    t.rt(90)
    t.forward(bre)
    t.rt(90)
    t.forward(len)
    t.rt(90)
    t.forward(bre)
    t.end_fill()
len = float(input("Enter the length in meter: "))
bre = float(input("Enter the bredth  in meter: "))
print(area(len,bre))
t = turtle.Turtle()
print(canvas(len,bre))
