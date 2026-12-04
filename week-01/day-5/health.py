name = input("Name: ").strip().title()
weight = float(input("Weight (kg): "))
height = int(input("Height (cm): "))

height_m = height / 100
bmi = weight / (height_m ** 2)
water = weight * 0.033

print("----------------------------")
print(f"Hi {name}!")
print(f"BMI         : {bmi:.1f}")
print(f"Water / day : {water:.2f} L")
print("----------------------------")