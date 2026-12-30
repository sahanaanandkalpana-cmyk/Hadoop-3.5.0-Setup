#!/usr/bin/env python3

import sys
import csv

reader = csv.reader(sys.stdin)

header = next(reader, None)

for row in reader:
    try:
        if len(row) < 8:
            continue

        quantity = float(row[3])
        unit_price = float(row[5])
        country = row[7].strip()

        revenue = quantity * unit_price

        if country:
            print(f"{country}\t{revenue:.2f}")

    except (ValueError, IndexError):
        continue
