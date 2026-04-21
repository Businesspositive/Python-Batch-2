ex_tup = (1, 2, 3, 9, 76, 89, 899, 100, 1000)
ex_tup1 = tuple((3,4,5, 3, "Tanvi", [2,3,4]))

print(ex_tup, ex_tup1)

# print(dir(ex_tup1))

print(ex_tup1.count(3))
print(ex_tup1.index(3))

# Indexing and slicing on tuple
print(ex_tup[4])
print(ex_tup[2:5])
print(ex_tup[2:8:2])