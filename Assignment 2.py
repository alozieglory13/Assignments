# Movie lists
my_movies = ["Polygamist", "Queen'sMen", "Titanic", "Dune", "Joker", "BloodSisters", "Up", "Coco"]

Onyinye_movies = ["Polygamist", "Queen'sMen", "Dune", "Joker", "Toy Story", "Cars", "Coco", "Titanic"]

Favour_movies = ["Polygamist", "Queen'sMen", "Titanic", "Dune", "BloodSisters", "Up", "Cars", "Moana"]

# Convert lists to sets
me = set(my_movies)
Onyi = set(Onyinye_movies)
Favy = set(Favour_movies)

# Movies all three agree on
all_three = me & Onyi  & Favy
print("All three agree on:", all_three)

# Movies only I want
only_me = me - Onyi - Favy
print("Only I want:", only_me)

# Movies only two people want
print("Me and Onyi:", (me & Onyi) - Favy)
print("Me and Favy:", (me & Favy) - Onyi)
print("Onyi and Favy:", (Onyi & Favy) - me)

# Compromise picks (most agreed upon)
all_movies = me | Onyi | Favy

print("\nCompromise Picks:")
for movie in all_movies:
    count = (movie in me) + (movie in Onyi) + (movie in Favy)
    print(movie, "-", count, "votes")