""" 
import csv
with open('container.csv','r') as file:
    csv_reader=csv.reader(file)
    data=tuple(csv_reader)

for row in data:
    print(row)
    print(type(row))
 """
"""
 import csv
with open('container.csv','r') as file:
    csv_reader=csv.DictReader(file)
    data=tuple(csv_reader)

for row in data:
    print(row)
    print(type(row)) 
    """
""" import csv
header=[
    'S.No.',' Name ',' Address '
]
data=[
    {1 ,' Utsav ',' Nepal '},
    {2 ,' Rex ',' China '}
]
with open('container.csv','w') as f:
    csv_writer=csv.writer(f)
    csv_writer.writerow(header)
    csv_writer.writerows(data)  """
""" import csv
data=[
    {'S.No':1 ,'Name':'Utsav ','address':'Nepal '},
    {'S.No':2 ,'Name': 'Rex ','address':' China '}
]
field_name={'S.No','address','Name','address'}
with open('container.csv','w') as f:
    csv_writer=csv.DictWriter(f, fieldnames=field_name)
    csv_writer.writeheader()
    csv_writer.writerows(data) """

""" with open('sonj.json','r',encoding='utf-8') as f:
    content=json.loads(f)
print(type(content[1]))   """
''' data={'Course':'Python','Module':'File Handling'}
import json
with open('sonj.json','w',encoding='utf-8') as f:
    json.dump(data,f)
    data_json=json.loads(data)
    print(data_json)
    print(type(data_json))

import json
data = {'Course': 'Python', 'Module': 'File Handling'}
with open('sonj.json', 'w', encoding='utf-8') as f:
    json.dump(data, f)
json_string = json.dumps(data)      # dict -> JSON string
data_json = json.loads(json_string) # JSON string -> dict
print(data_json)
print(type(data_json)) '''
