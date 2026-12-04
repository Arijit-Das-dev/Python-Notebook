# ==========================================
# working with csv
# ==========================================

import csv

# example 1
with open(file="03-advance/csv/names.csv", mode="r") as csv_file:
    # reading csv files
    csv_reader = csv.reader(csv_file)

    # writing in csv files
    with open(file="03-advance/csv/new_names.csv", mode="w") as csv_file:
        # first set the file in which all the content will store
        csv_writer = csv.writer(csv_file)

        # only when write into the file
        for lines in csv_reader:
            csv_writer.writerow(lines)

# example 2
with open('03-advance/csv/spams.csv', 'w', newline='') as csvfile:
    spamwriter = csv.writer(csvfile, delimiter=' ', quotechar='|', quoting=csv.QUOTE_MINIMAL)
    spamwriter.writerow(['Spam'] * 5 + ['Baked Beans'])
    spamwriter.writerow(['Spam', 'Lovely Spam', 'Wonderful Spam'])