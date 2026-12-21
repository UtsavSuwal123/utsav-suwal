Employee_salary=(20000, 25000, 30000)
name=('Rabindra', 'Bob', 'Charlie')

find_index=len(name)
print(find_index)

sum_Employee_salary=sum(Employee_salary)
print(sum_Employee_salary)

print(sum_Employee_salary/find_index)

max_Employee_salary=max(Employee_salary)
print(max_Employee_salary) 

min_Employee_salary= min(Employee_salary)
print(min_Employee_salary)   
         
to_find_index=Employee_salary.index(max_Employee_salary)
name_employee=name[to_find_index]
print(name_employee) 

min_Employee_salary_index=Employee_salary.index(min_Employee_salary)
to_display_lowest_salary_employee=name[min_Employee_salary_index]
print(to_display_lowest_salary_employee)

counter=Employee_salary.count(25000)
print('Number of employees with salary 25000 is',counter)

Employee_salary=list(Employee_salary)
Employee_salary[1]=35000
Employee_salary=tuple(Employee_salary)
print(Employee_salary)

emp_1,emp_2,emp_3=name
sal_1,sal_2,sal_3=Employee_salary
print('The employees name is: \n',emp_1,emp_2,emp_3)
print('The employees salary is: \n',sal_1,sal_2,sal_3)

zip_employee_info=list(zip(name,Employee_salary))
print(zip_employee_info)

