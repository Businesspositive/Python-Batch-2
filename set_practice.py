ex_set = {'a', 'b', 'c', 'd', 'e'}
ex_set2 = set({1,2,3,4,5,6,7})
# print(type(ex_set))
# print(type(ex_set2))

# print(ex_set)
# print(ex_set2)

# print(ex_set[0]) set does not support indexing or slicing

ex_set.add(7)
ex_set.add(5)
# print(ex_set, "after adding")
# new_set = ex_set2.clear()
# print(new_set)
# print(ex_set2)

diff_set_ex = ex_set.difference(ex_set2)
diff_set_ex_2 = ex_set2.difference(ex_set)
# print(diff_set_ex, "differnce in set ex")
# print(diff_set_ex_2, "differnce in set ex 2")

ex_set.difference_update(ex_set2)
# print(ex_set, "diff update")

ex_set2.discard(10) # if you don't want an error if the element is not set then use this
# ex_set2.remove(10) # if you want an KeyError if the element not in the set
ex_set2.pop() # removes the first element from the set
# print(ex_set2)

ex_set.add(2)
ex_set.add(3)
print(ex_set)
print(ex_set2)
union_set = ex_set.union(ex_set2)
intersection_set = ex_set.intersection(ex_set2)
# print(ex_set.union(ex_set2), "Union")
# print(ex_set.intersection(ex_set2))
print(union_set, "union")
print(intersection_set, "Intersection")
# print(ex_set.intersection(ex_set2))



# print(dir(ex_set2))

