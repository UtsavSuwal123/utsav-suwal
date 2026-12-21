import csv
with open("data.csv", "r") as file_obj:
	csv_reader = csv.DictReader(file_obj)
	data = list(csv_reader)
print(data)