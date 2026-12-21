"""
Error Handling
Write a function that takes a string and returns number of lowercase characters in it. Ensure TypeError is handled. 
"""
"""
def taker(container):
    try:
        if type(container) != str:
            raise TypeError("Enter only a string")

        counter = 0
        for i in container:
            if i.islower():
                counter += 1

        return counter

    except TypeError as e:
        print(e)

print(taker("sameEpada"))
print(taker(123))
"""

"""

Write a function that takes mass in kg and volume in cubic meter and returns density. Ensure ZeroDivisionError and TypeError is handled.

"""

""" 
def density(mass_in_kg, volume_in_cubic_meter):
    try:
        density = mass_in_kg / volume_in_cubic_meter
        return density
    except ZeroDivisionError:
        return "Volume cannot be zero."
    except TypeError:
        return "Mass and volume must be numbers."
print(density(23, 1))      
print(density(23, 0))      
print(density("23", 1))    
print(density(23, "1"))   
"""


""" 
Write a function get_name that accepts a dictionary and returns the value of key name. Ensure KeyError is handled.
"""
"""
student_1={
    'name':'UTSAV suwal',
    'Age':18
}
def get_name(container):
    try:
        print(container.get('name'))
    except KeyError:
        print('It occurs key Error')
get_name(student_1) 
"""

""" Write a function get_third_element that accepts a list and returns the third element. Ensure IndexError is handled.  """
""" 
container=['Utsav','Sampada','Radha','Sandya']
def get_third_element(accept_list):
    try:
        return accept_list[2]
    except IndexError:
        print('Enter valid index')
print(get_third_element(container)) 
"""



#Raising Error
""" 
Write a function can_drink that takes age and checks if user can drink. If user is 18+, return True else return False. 
Note: You need to raise TypeError if age is not integer value, ValueError if age is below 0, AssertionError if age is above 100.

"""
""" 
def can_drink(age):
     if type(age) != int:
         raise TypeError('You Need to enter integer for age!') 
     if age<=0:
         raise ValueError('You Need to enter positive value  for age!')
     if age>=100:
         raise ValueError('You Need to enter  value less than 100 for age!')
     if age >= 18:
        return True
     else:
        return False
print(can_drink(-2)) 
"""

""" 
Create a function get_age that calculates and returns age on passing birth year. Note: You need to raise appropriate exception if birth year
is in invalid format or if in future. age that is returned by function has to be integer. 
"""
"""
current_year=2026
def get_age(birth_year):
    try:
     if birth_year>2026: 
        raise ValueError('Enter real Birth date:')
    except TypeError:
        print('You need to Enter integer date:')
    current_age=current_year-birth_year
    return current_age
print(get_age(2008))
"""

#Implementation
""" 
You have employee record details in file employee_info.csv. Your company is hosting a party and needs to plan drink 
logistics. Write a program that reads the employee_info.csv file, calculates each employee's age using the previously defined function, and 
determines whether the employee is eligible to drink. Then generate a JSON file named drink_logistic.json in the format
{"hard_drink": 5, "soft_drink": 5}, based on the number of employees who can drink and those who cannot. 
"""
import csv
import json
from datetime import datetime

def calculate_age(birth_year):
    current_year = datetime.now().year
    return current_year - int(birth_year)

hard_drink = 0
soft_drink = 0

with open("employee_info.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        age = calculate_age(row["birth_year"])

        if age >= 18:
            hard_drink += 1
        else:
            soft_drink += 1

drink_logistic = {
    "hard_drink": hard_drink,
    "soft_drink": soft_drink
}

with open("drink_logistic.json", "w") as file:
    json.dump(drink_logistic, file)

print("JSON file created successfully!")
print(drink_logistic)