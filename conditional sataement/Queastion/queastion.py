# ---------- Conditional Statement Queastin---------#

# Q.1  write a program to check if a number is positive

# num = int(input("enter your number: "))
# if num > 0:
#     print("positive")

# else:
#     print("negative")

# Q.2  write a program to check whether a number is odd or even.

# num = int(input("Enter the number: "))

# if num % 2 == 0:
#     print("Even Number")

# else:
#     print("it is an odd number:")


# Q.3 write a program to create area calculater

print ("*****CALCULATOR******8")
print(""" press 1 to get the area of  square 
      press 2 to get to area of retangle
      press 3 to to get the area of circle
      press 4 to get the area of triangle""")
choice = int(input("Enter a number between 1-4: "))

if choice == 1:
    side = float(input("enter the lenth of one side: "))
    area = side**2
    print("the area of square is ", area)

elif choice == 2:
    length = float(input("enter the length of the retangle"))
    width = float(input("enter the width of the retangle: "))
    area = length*width

elif choice == 3:
    radius = float(input("enter the radious of the circle"))
    area = ((22/7)* (radius**2))
    print ("the area of the circle is", area)

elif choice == 4:
    base = float (input("enter the base of the traingle: "))
    height = float(input("enter the height of the traingle: "))
    area = 0.5*base*height
    print("the area of the traingle: is", area)

else:
    print("invalid input")