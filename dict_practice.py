# dictionary is a datatype which contains key value pairs

ex_dict = dict((("name", "Tanvi"), ("Age", 30), ("Address" ,"Gurgaon")))

ex_dict_2 = {"name": "Vishwajeet", "Age": 31, "Address" : "Gorakhpur"}

# if you know the key, then you can get the value in O(1) time complexity
print(ex_dict['name'], "first method to get value from a key")
print(ex_dict_2.get('Address'), "second method to get a value from a key")

# print(type(ex_dict))
# print(type(ex_dict_2))
# print(dir(ex_dict))

copy_dict = ex_dict.copy()
print(copy_dict)

items = ex_dict_2.items()
print(items, "items in variable")

print(list(ex_dict.items()))

keys = ex_dict.keys()
print(list(keys), "keys")

values = ex_dict.values()

print(list(values), "values")

from_keys = ex_dict_2.fromkeys(["num1", "num2", "num3"], None)
print(from_keys)

popped_value = ex_dict_2.pop("name")
print(ex_dict_2)
print(popped_value)

del ex_dict["name"]
print(ex_dict, "after del keyword")

pop_item_val = ex_dict_2.popitem()
print(ex_dict_2, "after pop item")
print(pop_item_val)

ex_dict.setdefault("Agee", 50) # adds a new key with default value provided if 
#key doesnot exists in the dict if it exists it does nothing

ex_dict["Age"] = 50 # update an existing key if the provided key exists else adds a new key with the provided value
ex_dict["phone"] = 88967409128

ex_dict.update({"Age":40}) # update the exixting key
ex_dict.update({"Emp_id": 20334}) # adds a new key value pair
print(dir(ex_dict))


