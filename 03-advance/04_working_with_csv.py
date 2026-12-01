import csv

with open(file="03-advance/csv/names.csv", mode="r") as csv_file:
    csv_data = csv.reader(csv_file)
    for lines in csv_data:
        print(lines)
    csv_file.close()