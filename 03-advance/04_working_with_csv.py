import csv

with open(file="03-advance/csv/names.csv", mode="r") as csv_file:
    # reading csv files
    csv_reader = csv.reader(csv_file)

    # writing in csv files
    with open(file="03-advance/csv/new_names.csv", mode="w") as csv_file:
        csv_writer = csv.writer(csv_file)

        for lines in csv_reader:
            csv_writer.writerow(lines)