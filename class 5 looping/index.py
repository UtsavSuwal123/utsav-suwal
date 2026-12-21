""" # WRITe code to display from 1 to 10
for i in range(1,6):
    print(i)

n=1
while n<=5:
    print(n)
    n+=1

 """
 
""" 
n=int(input('Enter number'))
  for i in range(1,6):
    mul=n*i
    print(f'{n} * {i} = {mul:2}')
 """
 
""" i=1
while i<=10:
    print(f'{n:2} * {i:2} = {n*i:2}')
    i+=1 """

""" 
for i in range(2,21,2):
    num=i
    if i%2==0:
        i=i**2
        print(f'{num:2} ^ {2:2} = {i:2}') """
""" n=2
while n<20:
    sq=n**2
    print(f'{n} ^ {2} = {sq}') 
    n+=2 """

""" container=['Utsav','Sampada','Rex','Sandhya']
for selector in container:
    if selector=='Utsav':
      continue
    print(selector.upper())


for selector in container: 
    if selector=='Sampada':
      break
    print(selector.lower()) """


''' 
numbers = [10, 11, 28, 80, -10, 12]
for i in numbers:
    if i % 5 == 0:
        print(f'{i * 2}\n')
        break
for i in numbers:
    if i % 7 == 0:
        print(f'{i / 2}\n')
        break
for i in numbers:
    if i < 0:
        break

    print(i) '''

''' 
for i in numbers:
    if i < 0:
        break
    elif i % 7 == 0:
        print(f'{int(i / 2)}')
    elif i % 5 == 0:
        print(f'{i * 2}')
    else:
     print(i)
     '''
     
''' 
for i in range(10):
  if i == 5:
    break
print(i) 
'''

''' 
i = 10
while i > 0:
	i = i - 1
	if i % 2 == 0:
		continue
	print(i)
 '''
 

'''

computer_number=15
for i in range(1,4):
    user_input=int(input('Guess a Number'))
    if computer_number==user_input:
        print('Congrats ! You Guess Correctly')
        break
    else:
        print('invalid Guess!')
print('Your chace is finish') 

'''

''' 

container=['Apple','Ball','Cat','Dog','Elephant']
container_dict={}
for i in container:
    initial_letter=i[0]
    container_dict[initial_letter]=i
    
print(container_dict) 
my_disc={i[0] : i for i in alphabet_set}
print(my_disc)

'''


alphabet_set={'Apple','Ball','Cat','Dog','Elephant'}

''' 
disc_create={}
for i in alphabet_set:
    lower_trans=i.lower()
    disc_create[lower_trans]=len(i)
    
print(disc_create)
#ORRRRRR
container={i.lower():len(i) for i in alphabet_set}
print(container)
 '''
 
'''
def summer(a,*args):
    print(args)
    print(type(args))
    
summer(6,2,3)  
'''


''' 
def calculator(operator,*args):
    if operator=='+':
        print(sum(args))
    elif operator=='*':
        mul=1
        for i in args:
            mul=mul*i
        print(mul)
    else:
        print('Invalid Operstor')
        
calculator('*',1,2,3,4,5)

'''
        
        



