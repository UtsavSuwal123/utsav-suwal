''' for i in range(1,11):
    print(i)
     '''
''' 
n=0
while n<10:
    n=n+1
    print(n)
    '''
    
''' 
num_tuple=(1, 4, 7, 12, 20)
container={x for x in num_tuple if x%2==0}
print(container)
print(sum(container))
'''

'''
num_set = {1, 3, 5, 7, 9,2}
find_odd ={i for i in num_set if i%2==1}
print(find_odd)
f=1
for i in num_set:
    if i%2==1:
     f=f*i
print(f) 
'''

num=7
f=1

'''
for i in range(1,num+1):
    f=f*i
print(f) 
'''

''' 
while 1<=num:
    f=f*num#7 42 
    num=num-1#6 5
print(f) 
'''



''' 

num_container=[1,21,32,3,42,45]
sec_large=num_container[0]
large=num_container[0]
for i in num_container:
    if i>large:
        sec_large=large
        large=i
    elif (i>sec_large) & (i!=large):
        sec_large=i
        
print(sec_large)
print(large)
 '''
 
 
''' 
container = {1, 4, 5, 7, 8, 12}
evaluated_data = []

for i in container:
    if i == 8:
        break
    elif i == 4:
        continue
    elif i % 2 == 0:
        evaluated_data.append(i * 3)
    else:
        evaluated_data.append(i * 2)

print(evaluated_data) 
'''



''' 
student_record={'9843':
         { 
     'course': 'Python', 'name': 'Ram', 'present': False
         }, 
         '98432':
         { 
     'course': 'Python', 'name': 'alex', 'present': False
         },
    '9844': 
        {
            'course': 'Java', 'name': 'Shyam', 'present': True
            }
        }
for i in student_record:
    if student_record.get(i).get('present')== False and student_record.get(i).get('course')=='Python':
        print(f'student who are absent in Python class is {student_record.get(i).get('name')}')
        
        '''

''' fruits_name=['apple','Arjun','mango','Orange','bAnana']
new_list=[]
for i in fruits_name:
    if i.startswith('A') or i.startswith('a'):
        changer=i.upper()
        new_list.append(changer)
    else:
         changer=i.lower()
         new_list.append(changer)
print(new_list) '''
#2,3,5,7,11,13,17,19,23,29
#DOUBT CODE
''' def is_prime(num):
    if num < 2:
        return False

    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False

    return True


# Generate first 20 prime numbers
prime_list = []
number = 2

while len(prime_list) < 20:
    if is_prime(number):
        prime_list.append(number)
    number += 1

print(prime_list) '''

''' string_container=str(input('Enter any sentence'))
dic_container={}
counter=0
for i in string_container:
    if i in dic_container:
        dic_container[i]=dic_container[i]+1
    else:
        dic_container[i]=1

   
print(dic_container) '''


#Loop challange
text = input('Enter any String \n')
def change_case(sentence):
    result = ""
    words = sentence.split()
    for word in words:
        new_word = word[0].upper() 
        for i in range(1, len(word)):
            prev = word[i - 1].lower()
            curr = word[i]
            if prev == curr.lower():
                new_word += curr
            elif prev < curr.lower(): 
                new_word += curr.upper()
            else: 
                new_word += curr.lower()
        result += new_word + " "
    return result.strip()
print(change_case(text))