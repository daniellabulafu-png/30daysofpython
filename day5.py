# Day 5 - 30DaysOfPython Challenge: Lists
from countriesday5 import countries

#Declare an empty list
lst = []

#Declare a list with more than 5 items
fruits = ["mango", "passion fruit", "apple", "jackfruit", "orange", "carrot"]

#Find the length of your list
print(len(fruits))

#Get the first item, the middle item and the last item of the list
print(fruits[0],fruits[len(fruits)//2], fruits[-1])

#Declare a list called mixed_data_types, put your(name, age, height, marital status, address)
mixed_data_types = ["Daniella", 19, "165cm", "Single", "US"]

#Declare a list variable named it_companies and assign initial values Facebook, Google, Microsoft, Apple, IBM, Oracle and Amazon.
it_companies = ["Facebook", "Google", "Microsoft", "Apple", "IBM", "Oracle", "Amazon"]

#Print the list using print()
print(it_companies)

#Print the number of companies in the list
print(len(it_companies))

#Print the first, middle and last company
print(it_companies[0], it_companies[len(it_companies)//2], it_companies[-1])

#Print the list after modifying one of the companies
it_companies[1] = "Samsung"
print(it_companies)

#Add an IT company to it_companies
it_companies.append("Alphabet")

#Insert an IT company in the middle of the companies list
it_companies.insert(len(it_companies)//2, "NVIDIA")

#Change one of the it_companies names to uppercase (IBM excluded!)
it_companies[1] = it_companies[1].upper()
print(it_companies)

#Join the it_companies with a string '#;  '
it_companiesjoin = "#; ".join(it_companies)
print(it_companiesjoin)

#Check if a certain company exists in the it_companies list.
print("Alibaba" in it_companies)

#Sort the list using sort() method
it_companies.sort()
print(it_companies)

#Reverse the list in descending order using reverse() method
it_companies.reverse()
print(it_companies)

#Slice out the first 3 companies from the list
print(it_companies[3:])

#Slice out the last 3 companies from the list
print(it_companies[-3:])

#Slice out the middle IT company or companies from the list
mid = len(it_companies)//2
if len(it_companies) % 2 == 1:
    del it_companies[mid]
else:
    del it_companies[mid - 1: mid + 1]
print(it_companies)

#Remove the first IT company from the list
it_companies.pop(0)
print(it_companies)

#Remove the middle IT company or companies from the list
it_companies.pop(mid)
print(it_companies)

#Remove the last IT company from the list
it_companies.pop(-1)
print(it_companies)

#Remove all IT companies from the list
it_companies.clear()
print(it_companies)

#Destroy the IT companies list
del it_companies

#Join the following lists: front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux'] and back_end = ['Node','Express', 'MongoDB']
front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node','Express', 'MongoDB']
front_end.extend(back_end)
print(front_end)

#After joining the lists in question 26. Copy the joined list and assign it to a variable full_stack, then insert Python and SQL after Redux.
full_stack = front_end
adding = "Python", "SQL"
full_stack.extend(adding)
print(full_stack)

ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
#Sort the list and find the min and max age
ages.sort()
min, max = ages[0], ages[-1]
print(f'Min = {min} and and Max = {max}')

#Add the min age and the max age again to the list
ages.append(19)
ages.append(26)
print(ages)

#Find the median age (one middle item or two middle items divided by two)
ages.sort()
mid = len(ages)//2
if len(ages) % 2 == 1:
    print(ages[mid])
else:
    print((ages[mid+1]+ages[mid-1])/2)

#Find the average age (sum of all items divided by their number )
n = 0
for i in ages:
    n = n + i
avg = n/len(ages)
print(avg)

#Find the range of the ages (max minus min)
print(max-min)

#Compare the value of (min - average) and (max - average), use abs() method
print(abs(min- avg) == abs(max - avg))

#Find the middle country(ies) in the countries list
mid = len(countries) // 2
if len(countries) % 2 == 1:
    print(f"The middle country is {countries[mid]}")
else:
    print(f"There are two middle countries: {countries[mid - 1]} and {countries[mid]}")

#Divide the countries list into two equal lists if it is even if not one more country for the first half.
if len(countries) % 2 == 0:
    list1 = countries[:len(countries)//2]
    list2 = countries[len(countries)//2:]
else:
    list1 = countries[:len(countries)//2 + 1]
    list2 = countries[len(countries)//2 + 1:]

#['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']. Unpack the first three countries and the rest as scandic countries.
country = ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']
china, russia, usa, *rest = country
