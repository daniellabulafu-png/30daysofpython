# Day 4 - 30DaysOfPython Challenge: Strings

#Concatenate the string 'Thirty', 'Days', 'Of', 'Python' to a single string, 'Thirty Days Of Python'.
a,b,c,d = "Thirty", "Days", "Of", "Python"
space = ' '
string = a + space + b + space + c + space + d
print(string)

#Concatenate the string 'Coding', 'For' , 'All' to a single string, 'Coding For All'.
comp = "Coding", "For", "All"
string2 = ''.join(comp)
print(string2)

#Declare a variable named company and assign it to an initial value "Coding For All".
company = "Coding For All"

#Print the variable company using print().
print(company)

#Print the length of the company string using len() method and print().
print((len(company)))

#Change all the characters to uppercase letters using upper() method.
print(company.upper())

#Change all the characters to lowercase letters using lower() method.
print(company.lower())

#Use capitalize(), title(), swapcase() methods to format the value of the string Coding For All.
print(company.capitalize())
print(company.title())
print(company.swapcase())

#Cut(slice) out the first word of Coding For All string.
print(company[6:])

#Check if Coding For All string contains a word Coding using the method index, find or other methods.
coding = company[:6]
print(coding)
print(company.find('Coding'))
print(company.count('Coding'))

#Replace the word coding in the string 'Coding For All' to Python.
print(company.replace('Coding', 'Python'))

#Change "Python for Everyone" to "Python for All" using the replace method or other methods.
string3 = "Python for Everyone"
print(string3.replace("Everyone","All"))

#Split the string 'Coding For All' using space as the separator (split()) .
string4 = "Coding For All"
print(string4.split())

#"Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon" split the string at the comma.
string5 = "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon"
print(string5.split(','))

#What is the character at index 0 in the string Coding For All.
print(company[0])

#What is the last index of the string Coding For All.
print(company[-1])

#What character is at index 10 in "Coding For All" string.
print(company[10])

#Create an acronym or an abbreviation for the name 'Python For Everyone'.
string5 = "Python For Everyone".split() 
astring5 = print(f'{string5[0][0]}{string5[1][0]}{string5[2][0]}')
"""Splits string5 into 3 seperate strings by word, and then finds the first item 
in the split string and first character of that item, and continues doing the same for the rest"""

#Create an acronym or an abbreviation for the name 'Coding For All'.
string6 = "Coding for All".split()
astring6 = print(f'{string6[0][0]}{string6[1][0]}{string6[2][0]}')

#Use index to determine the position of the first occurrence of C in Coding For All.
print(string4.index('C'))

#Use index to determine the position of the first occurrence of F in Coding For All.
print(string4.index('F'))

#Use rfind to determine the position of the last occurrence of l in Coding For All People.
print(string4.rfind('l'))

#Use index or find to find the position of the first occurrence of the word 'because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
sentence = "You cannot end a senteance with because because because is a conjunction"
print(sentence.find('because'))

#Use rindex to find the position of the last occurrence of the word because in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
print(sentence.rindex('because'))

#Slice out the phrase 'because because because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
print(sentence[31:55])

#Find the position of the first occurrence of the word 'because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
print(sentence.index('because'))

#Slice out the phrase 'because because because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
print(sentence[31:48 + len('because')])

#Does 'Coding For All' start with a substring Coding?
print(string4.startswith('Coding'))

#Does 'Coding For All' end with a substring coding?
print(string4.endswith('coding'))

#'   Coding For All      '  , remove the left and right trailing spaces in the given string.
s = "'   Coding For All      '"
print(s.replace(" ",""))

#Which one of the following variables return True when we use the method isidentifier(): 30DaysOfPython or thirty_days_of_python
print("30DaysOfPython".isidentifier())
print("thirty_days_of_python".isidentifier())

#The following list contains the names of some of python libraries: ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']. Join the list with a hash with space string.
list = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
print('#'.join(list))

#Use the new line escape sequence to separate the following sentences.: I am enjoying this challenge. and I just wonder what is next.
print("I am enjoying this challenge. \n I just wonder what is next.")

#Use a tab escape sequence to write the following lines.
#Name      Age     Country   City
#Asabeneh  250     Finland   Helsinki
print("Name\t\tAge\tCountry\t\tCity\nAsabeneh\t250\tFinland\t\tHelsinki")

#Use the string formatting method to display the following:
#radius = 10
#area = 3.14 * radius ** 2
#The area of a circle with radius 10 is 314 meters square.
radius = 10
area = int(3.14 * radius ** 2)
print("The area of a circle with radius {} is {} meters square".format(str(radius), str(area)))

#Make the following using string formatting methods:
#8 + 6 = 14
#8 - 6 = 2
#8 * 6 = 48
#8 / 6 = 1.33
#8 % 6 = 2
#8 // 6 = 1
#8 ** 6 = 262144

print(f"8 + 6 = {8+6}\n"
      f"8 - 6 = {8-6}\n"
      f"8 * 6 = {8*6}\n"
      f"8 / 6 = {8/6:.2f}\n"
      f"8 % 6 = {8%6}\n"
      f"8 // 6 = {8//6}\n"
      f"8 ** 6 = {8**6}\n")


