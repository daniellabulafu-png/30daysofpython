# Day 3 - 30DaysOfPython Challenge: Operations


import math

age = 19
height = 165.7
c = 1 + 1j

def area_of_triangle():
    base = int(input("enter base: "))
    height = int(input("enter height: "))
    area = base*height
    print(f"The area of the triangle is {area}")

area_of_triangle()

def per_of_triangle():
    a = int(input("enter side a: "))
    b = int(input("enter side b: "))
    c = int(input("enter side c: "))
    per_of_triangle = a + b + c
    print(f'The perimeter of the triangle is {per_of_triangle}')

per_of_triangle()

def rectangle():
    width = int(input("what is the width of the rectangle? "))
    length = int(input("what is the length of the rectangle? "))
    area = length*width
    perimeter = 2*(length + width)
    print(f'The measurements of the rectangle, area is {area} and perimeter is {perimeter}')

rectangle()

def circle():
    radius = int(input("what is the radius of circle"))
    area = math.pi * radius**2
    circumference = 2 * math.pi * radius
    print(f'The area of your circle is {area} and the circumference of your circle is {circumference}')
circle()

#calculating slope of y = 2x-2
def slope(a,b):
    m1 = a
    x_intercept = int(- b/a), 0
    y_intercept = 0, b
    print(f'The slope of your line is {m1}, it intersects the x-axis at {x_intercept} and the y-axis at {y_intercept}')
slope(2,-2)

def slope2():
    p1 = (2, 2)
    p2 = (6, 10)
    m2 = (p2[1] - p1[1]) / (p2[0] - p1[0])
    ed = math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)
    print(f'The slope of your line is {m2:.2f}, and the euclidean distance is {ed:.2f}.')
slope2()

print(2 == (10-2)/(6-2))

#Calculate the value of y (y = x^2 + 6x + 9)
for x in range(-50, 100):
    y = x**2 + 6*x + 9
    if y == 0:
        print('y is 0 when x =', x)
        break
else:
    print('No solution')

print(f'python which has {len('python')} characters, is not equal to the length of dragon with {len('dragon')} characters') #meant to be false

print('on' in 'dragon' and 'on' in 'python')

print('jargon' in 'I hope this course is not full of jargon')

print('on' not in 'dragon' and 'on' not in 'python')

print(str(float(len('python'))))

print('Even' if int(input("enter a number: ")) % 2 == 0 else 'Odd')

print(7//3 == int(2.7))

print(type(10) == type('10'))

print(int(9.8) == 10)

def pay():
    hours = float(input('Enter hours: '))
    rate = float(input('Enter rate per hour: '))
    print(f'Your weekly earning is: {hours * rate:.2f}')
pay()

def seconds():
    years = int(input('Enter the number of years you have lived: '))
    print(f'You have lived: {years*365*24*60*60} seconds')
seconds()

for x in range(1,6):
    print(x, 1, x*1, x*x, x**3)












