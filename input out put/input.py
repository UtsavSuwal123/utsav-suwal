#Output and Formatting
''' Name=str(input("enter your name"))
price=int(input("enter price of a pen"))
print( f"{Name} bought a pen for ${price} ") 
'''



''' SN1="Item"
SN2="price"
print(f"{SN1:>5} {SN2:>13.5}")
print("-"*20)
product_1="Apple"
product_2="Banana"
product_3="Orange"
price_1=3
price_2=10
price_3=200
print(f"{product_1:<12} Rs.{price_1:>5}")
print(f"{product_2:<12} Rs.{price_2:>5}")
print(f"{product_3:<12} Rs.{price_3:>5}")
 '''
 
 
 
''' year=int(input("Enter the year: "))
month=int(input("Enter the month: "))
day=int(input("Enter the day: "))
print(f"Today's Date:{year}-{month:0>2}-{day:0>2}")
  '''
  
  
  
''' user_name=str(input("Enter your name:"))
mark_1=float(input("Enter 1st subject marks:"))
mark_2=float(input("Enter 2nd subject marks:"))
mark_3=float(input("Enter 3rd subject marks:"))
percentage=(mark_1+mark_2+mark_3)/300*100
print(f'{user_name} scored {percentage:.1f}% in exam.')
 '''
 
 
 
#Exercise 2: User Input

''' user_name=str(input("Enter your name:"))
print(f"Hello, {user_name}!") '''


 
''' birth_year=int(input("Enter your birth year:"))
current_year=int(input("Enter date of currrent year:"))
your_age=current_year-birth_year
print(f"Your age is: {your_age}") 
'''



'''
mass=float(input("Enter mass of a cube:"))
length=float(input("Enter length of a cube:"))
volume=length**3
density=mass/volume
print(f'The density of the cube is:{density:5f}')
 '''
 
 
 
''' 
len_ft=float(input("Enter length in feet:"))
len_m=len_ft*0.3048
print(f"Its value in meters is: {len_m:.2f}m") 
'''


''' 
file_name=str(input("Enter file name in the format of file.ext"))
extention=file_name.split(".")
extention_name=extention[1]
print(f"The extention name is: {extention_name}")
 '''
 
 

''' 
sentence=str(input("enter a sentence"))
split_sentennce=sentence.split()
print(f"the number of words in the sentence is:{ len(split_sentennce)}")
'''
 
 
 
''' 
num_1=int(input("Enter 1st Number:"))
num_2=int(input("Enter 2nd Number:"))
print(f'{num_1} + {num_2} = {num_1+num_2}')
print(f'{num_1} - {num_2} = {num_1-num_2}')
print(f'{num_1} * {num_2} = {num_1*num_2}')
print(f'{num_1} / {num_2} = {num_1/num_2}') 
'''
 