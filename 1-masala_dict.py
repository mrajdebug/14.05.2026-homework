import os
os.system ('cls')

cars = {
    "Malibu": 35000,
    "Spark": 12000,
    "Cobalt": 18000,
    "Tracker": 28000
}

eng_qimmat = max(cars.values())
eng_arzon = min(cars.values())

print("Eng qimmat mashina:", eng_qimmat)
print("Eng arzon mashina:", eng_arzon)

jami = 0

for i in cars:
    jami += cars[i]

# print(jami)

ortacha_qiymat = jami / 4
print("Avtomobillarning o'rtacha qiymatini:", ortacha_qiymat)

