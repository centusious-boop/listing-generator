import csv

TEMPLATE = "{name} - {condition}. {desc}\nPrice: ${price}. Tested, in stock."

with open("items.csv", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        print(TEMPLATE.format(**row), "\n")
