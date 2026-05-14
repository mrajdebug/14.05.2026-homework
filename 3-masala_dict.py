import os
os.system ("cls")

speed = {
    "Tesla": 250,
    "BMW": 240,
    "Mercedes": 260,
    "Audi": 230
}

qiymat = list(speed.values())
qiymat.sort(reverse=True)

for q in qiymat:
    for car in speed:
        if speed[car] == q:
            print(car, q)