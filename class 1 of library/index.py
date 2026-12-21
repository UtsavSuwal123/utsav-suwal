import os

folder_name='my_folder' 
os.mkdir(folder_name)


#wrong

file_name=r'F:\class 1 of library/2022-02.csv'


"""
 old_name=r'F:\class 1 of library/2022-01-03.csv'
new_name=r'F:\class 1 of library/20.csv'
os.rename(old_name,new_name)
 """

""" 
file_path=r'F:\class 1 of library/2022-01-02.csv'
print(os.path.exists(file_path))
 """
""" 
file_path=r'F:\class 1 of library/2022-01-02.csv'
print(os.path.getsize(file_path))
 """

"""
file_path=r'F:\class 1 of library/2022-01-02.csv'
os.remove(file_path)
os.rmdir(file_path)
 """


""" 
import random
random_number=random.random()
print(random_number)
for i in range(1,1000):
    random_int=random.randint(1,1000)
    print(random_int) 
"""

""" 
student_list=['Ram','Hari','Shyam','Utsav','Alex']
winner=random.choice(student_list)
print(winner)

student_list.remove(winner)
runner_ups=random.sample(student_list,3)
print(runner_ups)

cards=[1,2,3,4,5,6,7,8,9,10]
random.shuffle(cards)
print (cards)
 """

""" student_list=['Ram','Hari','Shyam','Utsav','Alex','sampada']
random.seed(10)
winner=random.choice(student_list)
print(winner)
#random.seed(10) 
winner=random.choice(student_list)
print(winner) """


####Math
""" 
import math
pi=math.pi
print(pi)
value=math.sin(pi)
print(value)

number = 3.141592653589793
rounded=round(number,2)
print(rounded)

degree_value=math.degrees(pi)
print(degree_value)


factorial=math.factorial(1000)
print(factorial)
 """


""" from mailerpy import Mailer

# App Password from Gmail
PASSWORD = 'yixc hmnk oehm rfaq'

# Create Mailer object
my_mailer = Mailer(
    "smtp.gmail.com",
    587,
    "utsavsuwal123@gmail.com",
    PASSWORD
)

# Receiver email
receiver = [
    "utsavsuwal123@gmail.com"
]

# Subject
subject = "Mail from Python"

# Body (must be a string)
body = 
Hello Sir,

How are you?

I am learning Python library modules.
This email is sent using the mailerpy library.

Thank you.
Regards,
Utsav Suwal


# Send mail
my_mailer.send_mail(receiver, subject, body)

print("Mail sent successfully!") """



