# Day 2 - 30DaysOfPython Challenge: Variables and built in functions

import math

# Exercise 1, Level 1

first_name = "Daniella"
last_name = "Bulafu"
full_name = first_name + ' ' + last_name
country = "Uganda"
city = "Kampala"
age = 19
year = 2026
is_married = False
is_light_on = True
best_friend1, best_friend2, best_friend3 = "Alina", "Angel", "Esu" 

# Exercise 2, Level 2

#printing out types
print(type(first_name))
print(type(last_name))
print(type(full_name))
print(type(country))
print(type(age))
print(type(year))
print(type(is_married))


#printing the length of the first name
print(len(first_name))

#comparing length of first name and last name
if len(first_name) > len(last_name):
    print(f'First name with {len(first_name)} characters is longer than the last name with {len(last_name)} characters')
else:
    print(f'Last name with {len(last_name)} characters is longer than the first name with {len(first_name)} characters') 

num_one = 5
num_two = 4
var_total = num_one + num_two
var_diff = num_one - num_two
var_div = num_one * num_two
var_rem = num_two % num_one
var_exp = num_one ** num_two
var_floor_divis = num_one // num_two

#radius of a circle problem
r = 30
area_of_circle = math.pi*r**2
circum = 2 * math.pi*r

def area():
    r = float(input("What is the radius of the circle? "))
    a = math.pi*(r**2)
    print(f"The area of the circle is: {a}")

area()

def personal_info():
    first_name = (str(input("What is your first name?" )))
    last_name = (str(input("What is your last name?" )))
    country = (str(input("What is your home country?" )))
    age = (int(input("How old are you?")))
    print(f'Information received: first name is {first_name}, last name is {last_name}, you are from {country}, and you are {age} years old')

personal_info()

