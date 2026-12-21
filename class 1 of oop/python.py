""" class People:
    def __init__(self, name, country, age, height, weight):
        self.name = name
        self.country = country
        self.age = age
        self.height = height
        self.weight = weight

    def eat(self):
        print(f"{self.name} is eating.")

    def sleep(self):
        print(f"{self.name} is sleeping.")

    def work(self):
        print(f"{self.name} is working.")


class Player(People):
    def __init__(self, name, country, age, height, weight, club):
        super().__init__(name, country, age, height, weight)
        self.club = club

    def play(self):
        print(f"{self.name} is playing for {self.club}.")


# Create object
haaland = Player("Erling Haaland", "Norway", 25, 194, 88, "Manchester City")

print(haaland.name)
print(haaland.age)
print(haaland.club)

haaland.eat()
haaland.sleep()
haaland.work()
haaland.play()

class Employee:
    def __init__(self,name,age,salary,experience):
        self.name =name
        self.age=age
        self.salary=salary
        self.experience=experience
    def attend_event(self,event_name):
        return f'Attending {event_name}' 
class Developer(People,Employee):
    def __init__(self,name,age,country,height,weight,salary,dress_code,company,experience):
        People.__init__(self,name,country,age,height,weight)
        Employee.__init__(self,salary,dress_code,company,experience)
d1=Developer('Ram',19,'USA',6,76,1000000,3232,'XvB',7)
d1.eat()
event_attendence=d1.attend_event('Python workshop')
print(event_attendence) """

#Create a class called BankAccount with attribute account_name,account_number,balance
#default value of attribute balance has to be zero
#add methods get_balance,withdraw_balance,add_balance
# on calling gat_balance it has to return current balance that user has 
#on calling with withdraw_balance the vavlue of atttribute balance has to deduct by amount being withdraw
#on calling with add_balance the valuye of attribute balance has to be added by amount being deposite

""" class BankAccount:
    def __init__(self, account_name, account_number, balance=0):
        self.account_name = account_name
        self.account_number = account_number
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def withdraw_balance(self, amount):
        if type(amount) not in (int, float):
            raise TypeError("Amount must be a number!")

        if amount > self.__balance:
            return "Insufficient balance."

        self.__balance -= amount
        return f"Withdrawn {amount}. Current balance: {self.__balance}"

    def add_balance(self, amount):
        if not isinstance(amount, (int, float)):
            raise TypeError("Amount must be a number!")

        self.__balance += amount
        return f"Deposited {amount}. Current balance: {self.__balance}"

    def __str__(self):
        return f"Name: {self.account_name}, Account No: {self.account_number}, Balance: {self.__balance}"
# Create objects
account_1 = BankAccount("Utsav", 213, 200000)
account_2 = BankAccount("Rex", 211)
account_3 = BankAccount("Alex", 212, 200050)

print(account_1)

print(account_1.get_balance())
print(account_1.withdraw_balance(5000))
print(account_1.add_balance(10000))
print(account_1.get_balance())

print(account_2)
print(account_2.get_balance())
print(account_2.withdraw_balance(5000))
print(account_2.add_balance(10000))
print(account_2.get_balance())

print(account_3)
print(account_3.get_balance())
print(account_3.withdraw_balance(5000))
print(account_3.add_balance(10000))
print(account_3.get_balance()) """
""" 
#Polymorphism
class NEPALI:
    def __init__(self,Name):
        self.Name=Name
    def greet(self):
        return f'Namaste!Mero Name {self.Name} Ho'
    
class ENGLISH:
    def __init__(self,Name):
          self.Name=Name
    def greet(self):
          return f'Hello! Its me {self.Name}'
    
nep=NEPALI('Utsav')
eng=ENGLISH('Alex')
print(nep.greet())
print(eng.greet()) """

#Function Overwritting\
""" class Animal:
    def speak(self):
        return f'HAHA'
class Dog(Animal):
    def speak(self):
     return 'HAW'
    
my_dog=Dog()
print(my_dog.speak())
my_animal=Animal()
print(my_animal.speak()) """

#Operator overloading
""" class vector2D:
    def __init__(self,x,y):
        self.x=x
        self.y=y

    def __repr__(self):
        return f'Vec({self.x}, {self.y})'
v_1=vector2D(2,3)
print(v_1) 

"""
""" class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __repr__(self):
        return f"Vec({self.x}, {self.y})"
    def magnitude(self):
        return (self.x**2 + self.y**2) ** 0.5
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)
    def __mul__(self, other):
        return Vector(self.x * other.x, self.y * other.y)
    def __lt__(self, other):
        if self.magnitude() < other.magnitude():
            return'Greater'
        else:
            return 'Lesser'


v_1 = Vector(3, 4)
v_2 = Vector(6, 8)
result_add = v_1 + v_2 
result_sub = v_1 - v_2
result_mul = v_1 * v_2
print(result_add)
print(result_sub)
print(result_mul)
print(result_add.magnitude())
print(v_1 < v_2)   # Uses __lt__() """

"""   """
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