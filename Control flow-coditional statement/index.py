#if-else
''' 

name=input('Enter your name')
birth_year=int(input('enter your birth_year'))
today_year=2082
if (today_year-birth_year)>18:
    print(f'{name}, You are eligible for voting.')
else:
    print(f'{name}, You are not eligible for voting.') 
    
'''


'''
num_1=int(input('Enter 1st number'))
num_2=int(input('Enter 2nd number'))
if(num_1 % num_2 == 0):
    print(f'{num_1} is divisible by {num_2}')
else:
    print(f'{num_1} is not divisible by {num_2}')
'''


'''
name=input('enter your name: \n')
age=int(input('Enter your age \n'))
salary=int(input('Enter your salary \n'))
if(age>21 and age<60 and salary>=30000):
    print(f' {name}, You are  eligible for loan.')
else:
    print(f' {name}, You are not eligible for loan.') 
    
'''


'''

enter_string=str(input('Enter a string to check,is it palindrom or not'))
reverse_string=enter_string[::-1]
if (enter_string == reverse_string):
    print(f'{enter_string} is a palindrome')
else:
    print(f'{enter_string} isnot a palindrome')
    
'''

'''
customer_balance=100000000
desired_amount=int(input(f'Enter amount to withdrwn'))
if(desired_amount<=customer_balance):
    print(f'{desired_amount} withdrawn successfully. New Balance: {customer_balance-desired_amount}')
else:
    print(f'Insufficient balance. You only have {customer_balance} in your account')
    
'''

#if-else ladder

'''

marks=int(input('Enter your marks'))
if(marks>=90):
    print(f'Your grade is A+')
elif(marks>=80 and marks<=90):
   print(f'Your grade is A')
elif(marks<=70 and marks>=60):
    print(f'Your grade is B')
else:
    print('You are Fail')
    
 '''
 
''' 
birth_year=int(input('Enter your birth year'))
current_year=2082
age=current_year-birth_year
#You are a teenager. (Rule: 0-12 => Child, 13-19 => Teenager, 20-59 => Adult, 60+ => Senior)
if(age>0 and age<=12):
    print('child')
elif(age>=13 and age<=19):
    print('Teenager')
elif(age>=20 and age<=59):
    print('Adult')
else:
    print('Senior') 
'''

''' 
a=int(input('Enter the value of a'))
b=int(input('Enter the value of b'))
c=int(input('Enter the value of c'))
if(a==b==c):
    print('The traingle is:Equilateral traingle')
elif(a==b or b==c or a==c):
    print('The traingle is:Isosceles traingle')
else:
    print('The traingle is:Scalene traingle') 
    
'''

'''
num_1=int(input('Enter 1st Number'))
num_2=int(input('Enter 2nd Number'))
if(num_1>num_2):
    print(f'The largest number is {num_1}')
else:
    print(f'The largest number is {num_2}') 
'''

""" 
hour_of_a_day=int(input('Enter for hour of the day (0-23) '))
if(hour_of_a_day>=5 and hour_of_a_day<=12):
    print('Good Morning')
elif(hour_of_a_day>=12 and hour_of_a_day<=17):
    print('Good Afternoon')
elif(hour_of_a_day>=17 and hour_of_a_day<=21):
    print('Good Evening')
elif(hour_of_a_day<=5 and hour_of_a_day<=21):
    print('Good Night')
else:
    print('invalid time') 
 """


    