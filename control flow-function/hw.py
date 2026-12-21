#Functions Basics
'''
def get_simple_interest(principal, rate, time):
    Si=(principal*rate*time)/100
    return Si

print(f'The simple intrest is {get_simple_interest(1000,12,5)}')
'''
''' 
def get_rectangle_area_perimeter(length, width):
  area=length*width
  perimeter=2*(length+width)
  return area,perimeter

print(f'The area  and perimerter are {get_rectangle_area_perimeter(10, 12)}')
'''


'''
def is_palindrome(string_num):
    reverse_number=string_num[::-1]
    if(string_num == reverse_number):
        print('True')
    else:
        print('False')
        
       
is_palindrome('op') 
'''

'''
def count_vowels(string):
    string = string.lower()
    return (string.count('a') + string.count('e') +
            string.count('i') + string.count('o') +
            string.count('u'))

print(count_vowels('RaMe')) 
'''


''' 
def get_square_root(num):
    square_root=num**0.5
    return square_root

print(get_square_root(4))
'''

#Using Functions

''' 
calculate_cube_of_a_number =lambda x:x**3    
print(calculate_cube_of_a_number(3)) 
'''

''' 
my_num = [1, 4, 7, 9, 12, 18]
select_multiple_of_three=list(filter(lambda num:num%3==0,my_num))
print(select_multiple_of_three) 
'''
''' 
my_num = [1, 4, 7]
cube_number=lambda x:x**3
print(list(map(cube_number,my_num)))
'''

'''
my_num = [1, 5, 7, 9]
from functools import reduce
print(reduce(lambda x,y:x*y,my_num)) 
'''

''' 
def get_product_remainder(num_1, num_2):
    return num_1*num_2, num_1 % num_2
   
product,remainder=get_product_remainder(3, 2)
print(product)
print(remainder)
'''
''' 
def sum_all(*args):
    total=0
    for i in args:
      total=total+i
    print(total)
print(sum_all(1,4,200))
    
 '''


'''
def greet(student_name,course='python'):
    return f'Hello, {student_name}, Welcome to {course} class.'

print(greet('Utsav Suwal') '''
    
    
'''
 You have a numbers stored in a list as [1, -3, 0, 2, 0, 7, 10, 8, -1].
    Write a function get_data(l, r, x) that find the sum of number from position l to r. 
    If 0 lies in that given range it has to be replaced by value x.

Example: if l = 2, r = 6 and x = 5 then sum of item from position 2 to 6 is 19
Since there are two zeros replacing it by 5 gives: 19 + 5 + 5 i.e. 29 as output. '''
''' num_container=[1,-3,0,2,0,7,10,8,-1]
def get_data(l, r, x):
    summer=sum(num_container[l:r+1])
    print(summer)
    for i in range(l,r+1):
        if num_container[i] == 0:
            summer=summer+x  
    print(summer)
    
get_data(2, 6, 5) '''