import math

cafe = "DiapaZon Cafe"

host = input("Your name: ")
host = host.strip().title()

bill_text = input("Bill (toman): ")
friends_text = input("Friends (without you): ")
tip_text = input("Tip percent: ")

bill = float(bill_text.replace(",", ""))
people = int(friends_text) + 1
tip_percent = int(tip_text)

tip = bill * tip_percent / 100
total = bill + tip
per_person = (bill + tip) / people
per_person_rounded = math.ceil(per_person / 1000) * 1000

words = host.split()

line = "=" * 34
print(line)
print(f"{cafe:^34}")
print(line)
print(f"Host        : [{host}]")
print(f"Bill        : {bill:>14,.0f}")
print(f"Tip {tip_percent}%     : {tip:>14,.0f}")
print(f"Total       : {total:>14,.0f}")
print(f"People      : {people:>14}")
print(f"Each pays   : {per_person_rounded:>14,.0f}")
print(f"Collected   : {per_person_rounded * people:>14,.0f}")
print(f"Initials    : [{words[0][0]}{words[-1][0]}]")
print(line)