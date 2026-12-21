""" 
Creating Classes
Create a class Car with following details:
Attributes: brand, model, color. Default value of color should be blue.
Methods: display_info, start_engine, stop_engine.
	display_info should return Brand: {brand}, Model: {model}, Color: {color}.
	start_engine should return "Engine of {self.brand} {self.model} started".
	stop_engine should return "Engine of {self.brand} {self.model} stopped".
Create two objects of Car class
	car_1 with brand Toyota, model Corolla and color Red.
	car_2 with brand Honda, model Civic.
Call display_info, start_engine and stop_engine for both objects and display the output.
"""

""" 
class car:
    def __init__(self,brand,model,color='blue'):
        self.brand=brand
        self.model=model
        self.color=color
    def display_info(self):   
        return f'Brand: {self.brand}, Model: {self.model}, Color:{self.color}'
    def start_engine(self):
        return f'Engine of {self.brand} {self.model} started'
    def stop_engine(self):
        return f'Engine of {self.brand} {self.model} stopped'

car_1=car('Toyota','Corolla','Red')
car_2=car('Honda','Civic')
print(car_1.display_info())
print(car_1.start_engine())
print(car_1.stop_engine())
print(car_2.display_info())
print(car_2.start_engine())
print(car_2.stop_engine())
"""

#Inheritance
""" 
Create a class Employee that has:
	attributes: name, dob, age, salary, skill_sets.

Create class Developer inheriting Employee that has:
	Additional  attribute: github_link, is_fullstack.
	method: show_profile that returns {name} has skills: s1, s2. Git: {git_link}.

Create class HR inheriting Employee that has:
	Additional  attribute: is_manager, onboard_rate.
	method: show_profile that returns {name} has skills: s1, s2. Onboard rate: {rate}.

    
5 developers and 2 HR joined the company. Create objects for them with random attribute.
Create list developers_list with all developer objects and list hr_list with all HR objects.
Loop through developers_list to display developer's name with both Python and Git skill.

"""
""" s1='python'
s2='Git'
class Employee:
    def __init__(self,name,dob,age,salary,skill_sets):
        self.name=name
        self.dob=dob
        self.age=age
        self.salary=salary
        self.skill_sets=skill_sets
class Developer(Employee):
   def __init__(self,name,dob,age,salary,skill_sets,github_link, is_fullstack):
       super().__init__(name,dob,age,salary,skill_sets)
       self.github_link=github_link
       self.is_fullstack=is_fullstack
   def show_profile(self):
       return f'{self.name} has skills: {s1}, {s2}. Git: {self.github_link}'
class HR(Employee):
    def __init__(self,name,dob,age,salary,skill_sets,is_manager, onboard_rate):
        super().__init__(name,dob,age,salary,skill_sets)
        self.is_manager=is_manager
        self.onboard_rate=onboard_rate
    def show_profile(self): 
        return f'{self.name} has skills:  {s1}, {s2}. Onboard rate: {self.onboard_rate}'
dev_1 = Developer("Utsav", "2008-03-31", 18, 50000, ["Python", "Git"], "github.com/utsav", True)
dev_2 = Developer("Sampada", "2009-02-20", 24, 55000, ["Java", "Git"], "github.com/sampada", False)
dev_3 = Developer("Ram", "2000-03-15", 25, 60000, ["Python", "Django"], "github.com/ram", True)
dev_4 = Developer("Hari", "1999-04-20", 26, 45000, ["C++"], "github.com/hari", False)
dev_5 = Developer("Sita", "2003-05-25", 22, 48000, ["Python", "Git"], "github.com/sita", True)

HR_1 = HR("Anu", "1998-06-10", 27, 40000, ["Communication"], True, 8)
HR_2 = HR("Bina", "1997-07-15", 28, 42000, ["Recruitment"], False, 9)
developers_list=[dev_1,dev_2,dev_3,dev_4,dev_5]
hr_list=[HR_1,HR_2]
for i in developers_list:
    if 'Python' in i.skill_sets and 'Git' in i.skill_sets:
        print(f'{i.name} has both python and Git skill')
        print(i.show_profile())
      """


""" Encapsulation
Question 4 of 4

Check
Create a class BankAccount that has:
	attributes: owner, __balance (private attribute with default value 0).
	methods: deposit, withdraw, get_balance, transfer.
		deposit to add amount to balance if it's is +ve.
		withdraw to subtract amount from balance if it's +ve and less than balance.
		get_balance to display current balance.
		transfer to transfer amount from one account to another.
Create two accounts account_1 with owner Rabindra and account_2 with owner John.
	Deposit 1000 to account_1 and 500 to account_2.
	Withdraw 200 from account_1 and 100 from account_2.
	Transfer 200 from account_1 to account_2. """

""" class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        self.amount = amount
        if amount > 0:
            self.__balance += amount
        return self.__balance

    def withdraw(self, amount_2):
        self.amount_2 = amount_2
        if self.__balance > 0 and self.__balance >= amount_2:   
            self.__balance -= amount_2
        return f'CURRENT Balance is {self.__balance} and withdraw amount is: {self.amount_2}'

    def get_balance(self):
        return f'Current Balance is {self.__balance}'
    def transfer(self, amount, another_account):
        self.another_account = another_account
        if self.__balance > 0 and self.__balance >= amount:      
            self.__balance -= amount                            
            another_account.__balance += amount                  
        return f'Current Balance is {self.__balance} after transferring {amount} to {another_account.owner}'   # CHANGED
account_1 = BankAccount("Rabindra")
account_2 = BankAccount("John")

Deposit_1 = account_1.deposit(1000)
Deposit_2 = account_2.deposit(500)

withdraw_1 = account_1.withdraw(200)
withdraw_2 = account_2.withdraw(100)

transfer_1 = account_1.transfer(200, account_2)

print(f'Account 1: {account_1.owner}, Balance: {account_1.get_balance()}')
print(f'Account 2: {account_2.owner}, Balance: {account_2.get_balance()}')

print(f'Deposit 1: {Deposit_1}, Deposit 2: {Deposit_2}')
print(f'Withdraw 1: {withdraw_1}')
print(f'Withdraw 2: {withdraw_2}')
print(f'Transfer 1: {transfer_1}')

 """
 class point:
    def __init__(self,x,y):
        self.x=x
        self.y=y

    def __repr__(self):
        return f'point({self.x},{self.y})'

    def dist_from_origin(self):
        return (self.x**2 + self.y**2)**0.5

    def __add__(self,other):
        summer_x=self.x+other.x
        summer_y=self.y+other.y
        return point(summer_x,summer_y)

    def __sub__(self,other):
        sub_x=self.x-other.x
        sub_y=self.y-other.y
        return point(sub_x,sub_y)

    def __lt__(self,other):
        return self.dist_from_origin() < other.dist_from_origin()

    def __gt__(self,other):
        return self.dist_from_origin() > other.dist_from_origin()

    def __le__(self,other):
        return self.dist_from_origin() <= other.dist_from_origin()

    def __ge__(self,other):
        return self.dist_from_origin() >= other.dist_from_origin()

    def __eq__(self,other):
        return self.dist_from_origin() == other.dist_from_origin()

    def __ne__(self,other):
        return self.dist_from_origin() != other.dist_from_origin()


con_1=point(1,2)
con_2=point(2,3)
print(con_1 + con_2)

p_1=point(3,4)
p_2=point(1,2)

print(p_1)
print(p_2)

p_3=p_1+p_2
print(p_3)

distance_1=p_1.dist_from_origin()
distance_2=p_2.dist_from_origin()

print(distance_1)
print(distance_2)

print(p_1>p_2)
print(p_1<p_2)
print(p_1>=p_2)
print(p_1<=p_2)
print(p_1==p_2)
print(p_1!=p_2)    



