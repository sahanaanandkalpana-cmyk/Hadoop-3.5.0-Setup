import openpyxl
import csv
import os

project_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

input_file = os.path.join(
    project_dir, "data", "raw", "Online Retail.xlsx"
)

output_file = os.path.join(
    project_dir, "data", "processed", "online_retail.csv"
)

workbook = openpyxl.load_workbook(
    input_file, read_only=True, data_only=True
)

sheet = workbook.active

with open(output_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    for row in sheet.iter_rows(values_only=True):
        writer.writerow([
            "" if value is None else value
            for value in row
        ])

workbook.close()

print("Excel successfully converted to CSV!")
print("Output file:", output_file)

