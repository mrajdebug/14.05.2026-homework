import os
os.system ("cls")

movies = {
    "Titanic": 1997,
    "Avatar": 2009,
    "Inception": 2010,
    "Interstellar": 2014
}

for i in movies:
    if movies[i] > 2000:
        print(i, movies[i])