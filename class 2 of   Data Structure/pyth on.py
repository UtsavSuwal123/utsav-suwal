my_number=[1,76,5,4,32,21]
""" my_number.sort()
print(my_number)
my_number.sort(reverse = True)
print(my_number)
 """

""" 
my_number=[1,76,5,4,32,21]
my_number_sorted=sorted(my_number)
print(my_number_sorted) 
"""

""" 
my_str=['apple',' ball','orange' ,'Juice','aarati']
print(my_str)
my_str.sort( reverse=True)
print(my_str)
my_str.sort(key=len)
print( my_str)
my_str.sort(key=str.upper)
print( my_str)
 """

"""
 class_1=['Ram','Shyam', 'Hari','Gita']
class_2=['Utsav' ,'Sampada','Rex']
total_student=class_1+ class_2
print(total_student) 
"""

""" 
fruits=['Apple' ,'Banana']
fruits.extend('orange')
print(fruits) 
fruits.append('orange')
print(fruits) 
class_1=['Ram','Shyam', 'Hari','Gita']
class_2=['Utsav' ,'Sampada','Rex']
class_1.extend(class_2)
print(class_1)
 """

""" 
fruits=['apple','mango']
fruits_2= fruits
fruits.append('orange')
print(fruits)
print(fruits_2)

fruits=['apple','mango']
fruits_2= fruits.copy()
fruits.append('orange')
print(fruits)
print(fruits_2)

 """

#Tuple and its method
""" 
num_tuple=(1,3,5)
print(num_tuple)
print ( type(num_tuple)) 
"""


""" 
str_tuple=('Utsav','Sampada','Rex')
print(str_tuple)
print(type(str_tuple))

mix_tuple=('Utsav','Sampada','Rex',1,2,3,True,False)
print(mix_tuple)
print(type(mix_tuple))
second_element=mix_tuple[::-1]
print(second_element)
mix_tuple[-1]=True
print(mix_tuple)
 """

""" 
num_tuple=(12,2,3,43,'Hello')
num_1,*num_2=num_tuple
print(num_1)
print(num_2)
 """

#Zip
fruits=('Apple','Banana','Mango','Orange')
price=(100,200,300,400)
season=('always','summer', 'always','winter')
combined_data=zip(fruits,price,season)
list_combined_data=set(combined_data)
print(list_combined_data) 
