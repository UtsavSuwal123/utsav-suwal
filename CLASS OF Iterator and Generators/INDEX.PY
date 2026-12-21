""" my_list=[1,12,34,21,23]
type(my_list)
my_iterator=iter(my_list)
print(type(my_iterator)) """
""" 
my_iter=iter(range(1,10))
print(next(my_iter))
print(next(my_iter))
print(next(my_iter))
print(next(my_iter))
print(next(my_iter))
print(next(my_iter))
print(next(my_iter))
print(next(my_iter)) """

#Generator
""" def custom_generator(n):
    while n<100000000:
         if n%3==0 and n%2==1:
              yield n
         n=n+1
counter=custom_generator(100)
print(next(counter)) """

def my_container():
    yield 1
    yield 2
    yield 3
    yield 4
gem=my_container()
print(next(gem))
print(next(gem))