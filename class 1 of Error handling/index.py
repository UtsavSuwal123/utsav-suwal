#writE A program that take two innput from user num_1 and num_2
#calculate and ddisplay thr floor division value of num_1//num_2

"""
 try:
    num_1=float(input('Enter the value of num_1'))
    num_2=float(input('Enter the value of num_2'))
    floor_division=num_1//num_2
    print(f'{num_1} // {num_2} ={floor_division}')
except ZeroDivisionError:
    print('You are not allowed to enter 0 as 2nd number')
except ValueError:
    print('You are need to enter integer')
except:
    print('Other error')
else:
    print('No Error')
finally:
    print('Thanks for using our services')
      """


""" def user_input(length,breadth):
    if type(length) not in (int,float):
        raise TypeError('Length has to be integer or float')
    if type(breadth) not in (int,float):
        raise TypeError('Breadth has to be integer of float')
    if length<=0:
        raise ValueError('Length must be positive')
    if breadth<=0:
        raise ValueError('Breadth must be positive')
    area=length*breadth
    return area
print(user_input(2,8))
  """

students_name=['Ram','Shyam',5,'Hari']
error_name=[]
def send_email(name):
    if type(name)!=(str):
     raise TypeError('Enter string')
    print(f'Hello!{name}')
    print(f'How can I help you,{name}')
for student in students_name:
  try:
      send_email(student)
  except TypeError:
      print('This is a integer')
      error_name.append(student)
print(f'Error sending mail is: {error_name}')

