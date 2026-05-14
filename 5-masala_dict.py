import os
os.system ("cls")

car_count = {
    "Chevrolet": 120,
    "Toyota": 95,
    "BMW": 60,
    "Kia": 75
}

max_qiymat = max(car_count.values())
min_qiymat = min(car_count.values())
print(max_qiymat, min_qiymat)

max_car = ""
min_car = ""

for car in car_count:
    if car_count[car] == max_qiymat:
        max_car = car
    elif car_count[car] == min_qiymat:
        min_car = car

print("Eng ko`p sotilgan mashina:", max_car)
print("Eng kam sotilgan mashina:", min_car)


