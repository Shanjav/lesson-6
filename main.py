student=("Reema", 13, "Waching tv")

print(type(student))

# packing(the process of giving values to a tuple)

school = ("whalley range", "manchester", "whalley road")

# unpacking(this gives an object in the tuple multiple variales)

schoolname, city, road = school

print(city)

for i in school:
    print(i)

# tuple can be made without brackets

my_pets = "cats", "Dogs","rats"

print(my_pets)

print(my_pets[1])

# nested tuple

games = (("minecraft", "bedwars"), ("robloxs", "99 nights"), ("FNAF", "FNF"))

print(games[2][1])

manga = ("Japanese", ("MHA,", "JJK", "YGO"), [36, 32, 40])

print(manga[2][2])

print(manga[1][2])

# Tuples are unchangale, you can't change the value of the tuple(immutable)

#manga[1][2] = "KNY"
manga[2][2] = 50

print(manga)

fav_food = ("fried chicken", "daal", "chips")

food = ("egg", "bacon", "green beans")

# concatenation

print(fav_food + food)

print(len(food))

print(fav_food*3)

tuple1 = ("c","o","d","i","n","g")

print(tuple1[0:3])

# his makes it start from the start
print(tuple1[:3])

print(tuple1[2:6])

# this means too the end
print(tuple1[2:])

# this means from the start till the end.
print(tuple1[:])