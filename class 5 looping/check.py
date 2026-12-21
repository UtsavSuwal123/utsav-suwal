''' container_1=iter(range(1,100))
for i in range(1,100):
    print(next(container_1))
 '''
 
def count_up_to(n):
    	count = 1
     while count <= n:
		yield count
		count = count + 1

counter = count_up_to(3)
print(next(counter))  
print(next(counter))  
print(next(counter)) 