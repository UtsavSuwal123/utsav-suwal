student_info={
"9943":{"Ram","Python Data Science",30000,"lab 4",True},""
"9934":{"Hari","Python Data Science",25000,"lab 4",False},
"9841":{"Hari","Python",15000,"lab 5",True}

}
""" 
print(type(student_info))
"""
 #print(student_info)
"""
record_details=student_info.get("981",'Data is not found')
print(record_details)

record_details=student_info['9841']
print(type(record_details)) 
"""

language_translation={
    'one':'solo',
    'two':"Duo",
    'three':'tri'
}
"""
user_input=input('Enter a Number to translate: ').lower()
#user_input.lower()
chainging_form=language_translation.get(user_input,'Data is not found')
print(f'The translate of {user_input} is {chainging_form}') 

language_translation['four']='quart'
print(language_translation)
print(len(language_translation))
"""
"""
removed_data=language_translation.pop('one')
print(removed_data)
print(language_translation) 
"""
"""
dic_1={'a':'apple','b':'ball','c':'cat'}
dic_2={'c':'carrot','d':'dog'}
dic_1.update(dic_2)
print(dic_1)
 """

dic_1={'a':'apple','b':'ball','c':'cat'}
""" dic_1_copy=dic_1.copy()
dic_1['d']='dog'
print(dic_1)
print(dic_1_copy) 
"""

"""
dic_1_key=dic_1.keys()
print(dic_1_key)
dic_1_value=dic_1.values()
print(dic_1_value)
dic_1_items=dic_1.items()
print(dic_1_items)
check='a' in dic_1
print(check)
check_key='a' in dic_1.keys()
print(check_key)
check_value='a' in dic_1.values()
print(check_value) 
"""
num_list=tuple(range(3,11,3))
print(num_list)

