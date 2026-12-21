# Question 1:
# Store 5 students data in dict as
# {
#     "9843": {"name": "Rabindra", "age": 30, "course": "Python"},
#     "9844": {"name": "Hari", "age": 25, "course": "Java"},
#     ...
# }
# Save this data in file info.json.
import json
students = {
    "9843": {"name": "Rabindra", "age": 30, "course": "Python"},
    "9844": {"name": "Hari", "age": 25, "course": "Java"},
    "9845": {"name": "Sita", "age": 20, "course": "C"},
    "9846": {"name": "Gita", "age": 22, "course": "JavaScript"},
    "9847": {"name": "Ram", "age": 24, "course": "Python"}
}

with open("info.json", "w") as file_obj:
    json.dump(students, file_obj)

print("info.json created successfully.")


# Question 2:
# Load info.json file.
# Convert the data into a list of dictionary like
# [
#     {"phone":"9843","name":"Rabindra","age":30,"course":"Python"},
#     ...
# ]
# Save converted data in info.csv file.

import json
import csv

with open("info.json", "r") as file_obj:
    data = json.load(file_obj)

container = []

for phone in data:
    student = {
        "phone": phone,
        "name": data[phone]["name"],
        "age": data[phone]["age"],
        "course": data[phone]["course"]
    }

    container.append(student)

with open("info.csv", "w", newline="") as file_obj:
    fieldnames = ["phone", "name", "age", "course"]
    writing = csv.DictWriter(file_obj, fieldnames=fieldnames)
    writing.writeheader()
    writing.writerows(container)
print("info.csv created successfully.")


# Question 3:
# Read file election_result.json.
# Find name of winner, associated party and votes obtained.
import json
with open("election_result.json", "r") as file_obj:
    data = json.load(file_obj)

winner = data[0]

for candidate in data:
    if candidate["votes"] > winner["votes"]:
        winner = candidate

print("Winner Name :", winner["name"])
print("Party :", winner["party"])
print("Votes Obtained :", winner["votes"])


# Question 4:
# Read file election_result.json.
# Find total vote casted and average vote per candidate.

import json

with open("election_result.json", "r") as file_obj:
    data = json.load(file_obj)

total_votes = 0

for candidate in data:
    total_votes += candidate["votes"]

average_votes = total_votes / len(data)

print("Total Votes Casted :", total_votes)
print("Average Votes Per Candidate :", average_votes)


# Question 5:
# Convert the file election_result.json into election_result.csv.

import json
import csv

with open("election_result.json", "r") as file_obj:
    data = json.load(file_obj)

with open("election_result.csv", "w", newline="") as file_obj:

    fieldnames = ["name", "party", "votes"]

    writing = csv.DictWriter(file_obj, fieldnames=fieldnames)

    writing.writeheader()
    writing.writerows(data)

print("election_result.csv created successfully.")