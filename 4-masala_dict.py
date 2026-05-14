import os
os.system ("cls")

professions = {
    "Bill Gates": "Dasturchi",
    "Cristiano Ronaldo": "Futbolchi",
    "Elon Musk": "Tadbirkor",
    "Messi": "Futbolchi"
}

ism = input("Ismni kiriting: ")

if ism in professions: 
    print(professions[ism])
else:
    print("Siz no`tog`ri ism kiritingiz")
