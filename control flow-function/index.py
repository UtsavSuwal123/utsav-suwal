''' def sum(num_1,num_2):
    sum=num_1+num_2
    return sum
num1=int(input('Enter a Number'))
num2=int(input('Enter a Number'))
print(f'{num1} + {num2} = {sum(num1,num2)}') '''
'''
def calculator(num_1,num_2):
    sum=num_1+num_2
    diff=num_1-num_2
    return sum,diff

ans_1,ans_2=calculator(2,3)
print(ans_1)
print(ans_2) 
'''

''' def greet(user_name):
    print(f'Hello {user_name} ! Greeting from Broadway infosys')
greet('Utsav')
greet('Sampada') '''
''' l=int(input('Enter length'))
b=int(input('Enter breadth'))
def calculate_area(length,breadth):
    A=length*breadth
    return A
print(f'The area is {calculate_area(l,b)}') '''

''' def get_average(num_1,num_2,num_3):
    avg=(num_1+num_2+num_3)/3
    return avg

print(f'The average is {get_average(5,10,25)}') '''

''' num_1=3
def num():
    num_1=4
    print(num_1)

print(num_1)
num()
     '''
     
'''
def greet(name='Python'):
    print(f'Hello! {name}')
    
greet('data')
greet()
'''


'''
num_1=int(input('Num_1'))
num_2=int(input('Num_2'))
num_3=int(input('Num_3'))
def summer(num_1,num_2,num_3):
    if (num_1==2 and num_2==3 and num_3==4):
        total=num_1+num_2+num_3
        print(f'the total is : {total}')
    else:
        print('Enter a Valid Number')

summer(num_1,num_2,num_3)

'''
''' def is_even_number(num):
    if num%2==0:
        return 'True'
    else:
        return 'False'
OR...............
def is_even_number(num):
    return num%2==0
    
print(is_even_number(4))
    
number=int(input('Enter a Number'))
print(is_even_number(number)) '''
''' is_even_number_lambda=lambda num:num%2==0
print(is_even_number_lambda(3))
print(is_even_number_lambda(4))     '''
''' summer=lambda x,y:x+y
print(summer(3,4))  '''

''' marks={1,2,3,4,5,6,7,8,9}
filtered_result=list(filter(is_even_number_lambda,marks))
print(filtered_result) '''
''' container={1,2,3,4,5,6,7,8,9,122}
greater_than_20=lambda result : result>20
to_check_filter=list(filter(greater_than_20,container))
print(to_check_filter) '''

''' data=range(1,6)
square_number_map=list(map(lambda x:x**2,data))
print(square_number_map)

my_list=['sampada','alex','rex','utsav']
upper_my_list=list(map(str.upper,my_list)) #or list(map(lambda x:x.upper(),my_list))
print(upper_my_list) '''

input_data=range(1,6)
def multiplier(num_1,num_2):
    return num_1*num_2

from functools import reduce
reduicer=reduce(multiplier,input_data)
print(reduicer)