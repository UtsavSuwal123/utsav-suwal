''' 
student_info={'name': 'Ram', 'age': 22, 'grade': 'A', 'courses': ['DS', 'SQL']}
student_name=student_info.get('name')
student_age=student_info.get('age')
student_grade=student_info.get('grade')
student_courses=student_info.get('courses')
print(f'The name of the student is {student_name}')
print(f'The age of the student is {student_age}')
print(f'The grade of the student is {student_grade}')
print(f'The courses of the student is {student_courses}')
student_info['grade']='A+'
print(student_info)
student_info['level']='Beginner'
print(student_info)
student_info['courses'].append('python')
print(student_info)
student_info.pop('age')
print(student_info)
check='address' in student_info
print(check)
print(len(student_info))  
copy_info=student_info.copy()
copy_info['name']='Bob'
copy_info['grade']='B'
print(student_info)
print(copy_info)
 '''




#Membership and Update
''' 
coures_off_college={
    'course':['DS','SQL','Python'],
    'duration': [40, 50, 60]
                    }
if('Python' in coures_off_college.get('course')):
 print('Python is offered in college')
else:
    print('Python isnot offered in college')

'''


''' 
College_1_has_course={
    'python': {'duration': 3, 'type': 'basic'},
    'java': {'duration': 4, 'type': 'medium'}
    }
College_2_has_course = {
    'multimedia': {'duration': 2, 'type': 'basic'},
    'javascript': {'duration': 5, 'type': 'advanced'}
    }
College_1_has_course.update(College_2_has_course)
print(College_1_has_course) 
'''

''' 
translation_dict = {
    'hello': 'hola',
    'thank you': 'gracias',
    'goodbye': 'adios'
    }
world_in_english=str(input('Enter English world to translate')).lower()
translator=translation_dict.get(world_in_english,'Translation not found')
print(f'The meaning of {world_in_english} is {translator}') 
'''

''' 
num=list(range(0,21,2))
print(num) '''


''' 
num=list(range(30,1,-3))
print(num)
'''
