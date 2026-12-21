import csv
""" 
with open('container.csv','r') as container_csv:
     csv_reader=csv.reader(container_csv)
     printer=list(csv_reader)
print(printer)
"""

""" with open('container.csv','r') as con_obj:
    reading=csv.DictReader(con_obj)
    printer=list(reading)
for data in printer:
    print(data) """

""" 
container=[['Apple','Ball'],['cat','Dog'],['Elephant','Fish']]
with open('container.csv','w',newline='') as obj:
    writting=csv.writer(obj)
    writting.writerows(container)
 """
""" header=['Name','Surname','Cast','Age']
footer=[
    ['utsav','suwal','newar',18],
    ['sampada','khatri','xettri',17],
    ['alex','paudel','bauhn',16]
] """


""" data = [{"Name": "Rabindra", "Age": 30}, {"Name": "Hari", "Age": 25}]
with open("output.csv", "w", newline="") as file_obj:
	fieldname= ["Name", "Age"]
	csv_writer = csv.DictWriter(file_obj, fieldnames=fieldname)
	csv_writer.writeheader()
	csv_writer.writerows(data) """