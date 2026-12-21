''' 
Student_info=[["Utsav",18],["Sampada",18]]
print(f"The second student age is: {Student_info[1][1]}") 
'''             

''' 
mark_list=[100,80,90,80,99,78]
subject_list=['Math','Physics','Chemistry','Computer','English']
total=sum(mark_list)
print(f'Total:{total}')
print(f'Average: {total/len(mark_list)}')
print(max(mark_list))
print(min(mark_list))
subject_list[1]="python"
print("Updated List:",subject_list)
print(f'Mark obtained in {subject_list[2]} is {mark_list[2]}')
print(f'Mark obtained in {subject_list[-2]} is {mark_list[-2]}')
print(f'Mark obtained in last two subject is {mark_list[-2::]}')
print(f'Mark obtained in first three subjects is {mark_list[:3]}')
max_index_marks=mark_list.index(max(mark_list))
high_subject_index=subject_list[max_index_marks]
print(f'{high_subject_index} is the subject in which student scored highest marks')
lowest_marks_index=mark_list.index(min(mark_list))
print(f'Name of subject in which student scored lowest marks is {subject_list[lowest_marks_index]}')
find_80=mark_list.count(80)
print(f'Name of subjects in which student scored 80 is {find_80}')
 '''
 
 # Modifying List

Books_details= ['harry_potter','lord_of_rings','harry_potter']

'''
find_index=Books_details.index('harry_potter')
print(find_index) 
'''

'''
Books_details.pop(0)
print(Books_details)
'''

'''
enter_book_name=input('Enter book name').lower()
check=enter_book_name in Books_details
print(check) 
'''

'''
Books_details.append("the_hobbit")
print(Books_details) 
'''

'''
Books_details.insert(2,'game_of_thrones')
print(Books_details)
'''

'''
counter=Books_details.count('lord_of_rings')
print(counter)
'''

'''  
Books_details_remove=Books_details.pop(1)
print(Books_details_remove)
Books_details_add=Books_details.insert(1,'lord_of_rings')
print(Books_details) 
'''

'''
length=len(Books_details)
print(length)
'''

'''
Books_details_join=','.join(Books_details)
print(Books_details_join)
 '''

'''
book_2=['math','science','history']
Books_details.extend(book_2)
print(Books_details)
'''

''' 
Books_details.sort(key=len, reverse=True)
print(Books_details)
Books_details.sort(reverse=True)
print(Books_details) 
'''





















