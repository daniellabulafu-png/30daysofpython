# Day 6 - 30DaysOfPython Challenge: Tuples

#Create an empty tuple
tpl = ()

#Create a tuple containing names of your sisters and your brothers (imaginary siblings are fine)
sisters = ('Grace', 'Divine')
brother = ('Samuel',)

#Join brothers and sisters tuples and assign it to siblings
siblings = sisters + brother

#How many siblings do you have?
print(len(siblings))

#Modify the siblings tuple and add the name of your father and mother and assign it to family_members
siblings = list(siblings)
parents = ["Beatrice", "David"]
siblings.extend(parents) 
family_members = siblings
family_members = tuple(family_members)
print(family_members)

#Unpack siblings and parents from family_members
grace, divine, samuel, beatrice, david = family_members
print(family_members)

#Create fruits, vegetables and animal products tuples. Join the three tuples and assign it to a variable called food_stuff_tp.
fruits = ("jackfruit", "dragonfruit","banana", "pineapple", "mango")
vegetables = ("spinach", "broccoli", "onions", "garlic")
animals = ("lion", "leopard", "gazelle", "elephant", "hummingbird")
food_stuff_tp = fruits + vegetables + animals
print(food_stuff_tp)

#Change the about food_stuff_tp tuple to a food_stuff_lt list
food_stuff_lt = list(food_stuff_tp)

#Slice out the middle item or items from the food_stuff_tp tuple or food_stuff_lt list.
mid = len(food_stuff_lt)//2
if len(food_stuff_lt) % 2 == 1:
    print(food_stuff_lt[mid : mid + 1])
else:
    print(food_stuff_lt[mid - 1 : mid + 1])

#Slice out the first three items and the last three items from food_stuff_lt list
first_three = food_stuff_lt[:3]
last_three = food_stuff_lt[-3:]

#Delete the food_stuff_tp tuple completely
del food_stuff_tp

#Check if an item exists in tuple:
#print("gazelle" in food_stuff_tp)

nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')
#Check if Estonia is a nordic country
print("Estonia" in nordic_countries)

#Check if Iceland is a nordic country
print("Iceland" in nordic_countries)



