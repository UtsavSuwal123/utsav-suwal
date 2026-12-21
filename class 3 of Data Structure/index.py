#Stores Unique values,position doesnot matter first ko last ma basna sakxa)
""" 
integer_set={5,3,2,2,1,0}
print(integer_set)
print(type(integer_set))
"""
""" 
mixed_set={1,2,'apple',('223')}
print(mixed_set)
print(type(mixed_set)) 
"""

""" 

my_set={1,43,2}
my_set.add(12) # As similar as append but at random position
print(my_set)
 """

""" 
my_set={1,43,2}
my_set.add((1,2))
print(my_set)
"""


my_items={'Bag','Water Bottle'}  #SAME AS .extend() of list
""" wish_list={'laptop','mouse','Bag'}
my_items.update(wish_list)
print(my_items)
random_item=my_items.pop()
print(my_items)
print(random_item)
my_items.remove('mouse') #its gives error 
print(my_items)
my_items.discard('mouse') #its doesnot give error 
print(my_items)
 """
""" 
my_items.clear()
print(my_items)
del my_items
print(my_items)
"""

number={1,2,3,4,5,45,34,32}
""" total=sum(number)
print(total)
length=len(number)
print(length)
maximum=max(number)
print(maximum)
minnimum=min(number)
print(minnimum) """
""" 
sorted_number=sorted(number,reverse=True)
print(sorted_number)
 """
""" 
pets_name={'Dog','Cat'}
animal=pets_name.copy()
animal.add('Tiger')
print(pets_name)
print(animal) 
"""



""" 
python_student={'Ram','Hari','Gita'}
data_student={'Ram','Sita'}
js_student={'gita','Rex','Hari'} 
"""

""" 
python_and_data=python_student.intersection(data_student)
print(python_and_data)

all=python_student.intersection(data_student).intersection(js_student)
print(all)
#OR
all=python_student & data_student & js_student
print(all)
"""

"""
union_data=python_student.union(data_student).union(js_student)
print(union_data) 
"""

""" 
python_but_not_js=python_student.difference(js_student)
print(python_but_not_js)

python_but_not_js=python_student - js_student
print(python_but_not_js)
 """

""" 
only_py_only_data=python_student.symmetric_difference(data_student)
print(only_py_only_data)
"""

""" 
num_set_1={1,3,5}
num_set_2={1,2,3,4,5,6}
num_set_3={10,12}
is_disjoint=num_set_1.isdisjoint(num_set_2)
print(is_disjoint)
is_disjoint1=num_set_1.isdisjoint(num_set_3)
print(is_disjoint1)
check=num_set_1.issubset(num_set_2)
print(check)
check2=num_set_1.issuperset(num_set_2)
print(check2)
froze_set=frozenset(num_set_1)
print(froze_set)
print(type(froze_set)) 
"""
