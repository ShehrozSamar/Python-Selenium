import csv

with open('filehandling.csv', 'r') as file:
    reader = csv.reader(file)
    #next(reader)
    header = next(reader)
    print(header)
    for row in reader:
        value = int(row[4].split()[0])  # Convert the value to an integer
        if value < 10:
            print(row)

#print(header)
#print(row)