"""
CSV Files
Question 2 of 3

Check
Create a csv file std_1.csv with columns: Name, Age, Grade. Add 5 records to it using list of list.
Create a csv file std2.csv with columns: Name, Age, Grade. Add 5 records to it using list of dict.
Data Management 
"""

import csv


""" data=[
        ['Name','Age','Grade'],
        ['Utsav',18,'A'],
        ['Sampada',19,'B+'],
        ['Rex',20,'A+'],
        ['Shyam',20,'A+'],
        ['Sandhya',20,'A+']
    ]
with open('std_1.csv','w',newline='') as obj_list:
    conatiner=csv.writer(obj_list)
    conatiner.writerows(data)
 """


""" 
data=[
    {'Name':'Utsav','Age':1,'Grade':'1'},
    {'Name':'Sampada','Age':2,'Grade':'1'},
    {'Name':'Alex','Age':3,'Grade':'1'},
    {'Name':'Sandhya','Age':4,'Grade':'1'},
    {'Name':'Para','Age':5,'Grade':'1'}
] 
with open('std2_csv','w',newline='') as file_obj:
    fieldnames=['Name','Age','Grade']
    writting=csv.DictWriter(file_obj,fieldnames=fieldnames)
    writting.writeheader()
    writting.writerows(data)
 """

""" Read file 2022-01-03.csv and display records as list of list.
Read file 2022-01-03.csv and display records as list of dict. """

"""
 with open('2022-01-03.csv','r',newline='') as file_obj:
     reading=csv.reader(file_obj)
     container=list(reading)
     print(container)
      """

""" with open('2022-01-03.csv','r',newline='') as file_obj:
    reading=csv.DictReader(file_obj)
    lister=list(reading)
    print(lister)
 """




