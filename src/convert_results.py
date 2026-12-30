import csv
import json
import os

project_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

input_file = os.path.join(
    project_dir, "results", "country_revenue.txt"
)

output_file = os.path.join(
    project_dir, "results", "country_revenue.json"
)

data = []

with open(input_file, "r", encoding="utf-8") as file:
    for line in file:
        country, revenue = line.rstrip("\n").split("\t")
        data.append({
            "country": country,
            "revenue": float(revenue)
        })

data.sort(key=lambda item: item["revenue"], reverse=True)

with open(output_file, "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)

print("JSON file created successfully!")
print("Countries analysed:", len(data))
print("Saved at:", output_file)
