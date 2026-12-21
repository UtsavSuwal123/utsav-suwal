# Read data from marks.txt
with open(r'I:\class 1 FILE HANDLING\container\marks.txt', 'r') as f:
    container = f.read().splitlines()

summer = 0
count = 0

for i in container:
    i = i.strip()  

    if ',' in i:
        name, marks = i.split(',')
        summer += int(marks)
        count += 1
    else:
        print(f"Invalid line skipped: {i}")
if count > 0:
    avg = summer / count
else:
    avg = 0

# Write data to result.txt
with open(r'I:\class 1 FILE HANDLING\container\result.txt', 'w') as f:
    f.write("The students record:\n")

    for i in container:
        f.write(i + '\n')

    f.write(f"\nThe average is: {avg}")

print("Data has been written to result.txt")