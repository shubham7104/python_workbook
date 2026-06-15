'''
The surface of the Earth is curved, and the distance between degrees of longitude
varies with latitude. As a result, finding the distance between two points on the surface
of the Earth is more complicated than simply using the Pythagorean theorem.
Let (t1, g1) and (t2, g2) be the latitude and longitude of two points on the Earth’s
surface. The distance between these points, following the surface of the Earth, in
kilometers is:
distance = 6371.01 × arccos(sin(t1) × sin(t2) + cos(t1) × cos(t2) × cos(g1 − g2))

Create a program that allows the user to enter the latitude and longitude of two
points on the Earth in degrees. Your program should display the distance between
the points, following the surface of the earth, in kilometers.

Hint: Python’s trigonometric functions operate in radians. As a result, you will
need to convert the user’s input from degrees to radians before computing the
distance with the formula discussed previously. The math module contains a
function named radians which converts from degrees to radians.
'''
import math
a1 = round(math.radians(float(input("Enter the lat1: "))),2)
a2 = round(math.radians(float(input("Enter the lon1: "))),2)
b1 = round(math.radians(float(input("Enter the lat2: "))),2)
b2 = round(math.radians(float(input("Enter the lon2: "))),2)
dist = round(6371.01*math.acos(math.sin(a1)*math.sin(a2)+math.cos(a1)*math.cos(a2)*math.cos(b1-b2)),2)
print(f"\tco-ordinate 1:{a1,a2}")
print(f"\tco-ordinate 2:{b1,b2}")
print(f"Distance Between them: {dist} km.")