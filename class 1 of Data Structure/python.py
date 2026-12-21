""" 
fruits_name=['apple','Banana','mango ']
print(type( fruits_name)) """

""" 
lucky_number=[1 ,2,3,4]
print(type(lucky_number))
 """

""" 
mixed_list=["Nepal",True ,123,12.34,2+5j]
print(mixed_list)
 """


"""
mixed_list2=["Python",["Fundamentals","Data Structure"],("list"  ,3,{"paradon",False}), ("tuple",2),10.2,False]
print(mixed_list2) 
"""

""" 
my_list=[]
print(type(my_list))
print(my_list) 
"""

""" 
my_list=[100,200,180,"Utsav","Suwal","World Cup"]
second_list=my_list[-1]
print(second_list)
 """

""" 
country_capital=['NEPAL','KTM'],['INDIA','DEHLI'], ['BHUTAN','THIMPU']
print(country_capital[2][1][-1])
"""

#slicing
""" 
countries=['Nepal',' china', 'India','Korea','USA']
slic_countries=countries[1:5]
print(slic_countries)
 """
""" countries=['Nepal',' china', 'India','Korea','USA','fgh','fgd']
slic_countries=countries[3:-1]
print(slic_countries)
 """
""" 
countries=['Nepal',' china', 'India','Korea','USA']
slic_countries=countries[0:5:2]  #or #countries[::2]
print(slic_countries)
 """

""" 
countries=['Nepal',' china', 'India','Korea','USA']
countries[0]='china'
print(countries)
 """

"""
 countries=['Nepal',' china', 'India','Korea','USA']
slic_countries=countries.index('USA') #or #find
print(slic_countries) 
"""

"""
 text="Hello World ! its me Utsav "
print(len(text))
 """
#Repetation
"""
 cat="Meow"
print(cat*3)
 """


""" animal=['cat' ,'meow','Dog','Haw']
print(animal*3)
pets_name='--'.join(animal)
print(pets_name)
animal.append('haw')
print(animal)
animal.insert(1,"Haw")
print(animal)
removed_item=animal.pop(1)
print(removed_item)
print(animal)

 #index  based removal if no value of index t hen remove feom last
removed_item=animal.pop(-1) 
print(removed_item)
print(animal)

#value based  removal
animal.remove('cat')
print(animal)
 """

""" my_list=['os', 'Java','c','Math']
del my_list[0:2]
print(my_list)
 """

""" 
my_list=['os', 'Java','c','Math']
my_list.clear()
print(my_list) 
"""

""" 
my_list=['os', 'Java','c','Math'] 
recv_mylist=my_list[::-1]
print(recv_mylist)
 """

"""
my_list=['os', 'Java','c','Math'] 
my_list.reverse() #or reveresed(my_list)
print(my_list) 
"""

marks_list=[76,70,79,60,72]
total=sum(marks_list)
print(f"th sum of the list is: {total}")

minimum=min(marks_list)
print(minimum)
max=max(marks_list)
print(max)
len=len(marks_list)
print(len)
count=marks_list.count(70)
print(count)


