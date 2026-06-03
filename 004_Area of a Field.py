# question
'''
Create a program that reads the length and width of a farmer’s field from the user in
feet. Display the area of the field in acres.
'''
# Hint: There are 43,560 square feet in an acre.
def area(leng,wid):
    area1 = leng*wid
    return f"The area of field in {round(area1/43560,2)} square acre"
leng = int(input("Enter the length of field in feet: "))
wid = int(input("Enter the width of field in feet: "))
print(area(leng,wid))