name = "Vishwajeet"
print(type(name), "type of name")

name = ["Vishwajeet", "Tanvi", "Satyam"]

print(type(name), "type of name 2")

# we can declare any variable in python with any name,
#  it should not start with a number or any speacial charecter
# if we will declare two variables with the same name the variable value is always gonna refer to the
# last assigned value

x, y, z = 7, 8, 9

print(x, "value of x")
print(y, "value of y")
print(z, "value of z")

name1, name2, name3 = name

print(name1, "value of name1")
print(name2, "value of name2")
print(name3, "value of name3")


num1 = 5
num2 = 5.0

print(type(str(num1)), "num1")
print(int(num2), "num2")

name_tuple = ("Vishwajeet", "Tanvi", "Satyam")
name_list = list(name_tuple)
print(name_list, "tuple")


print(tuple(range(1,10,3)))

text_int = "5"

text_int_updated = int(text_int)

def sum_func(a:int = 0, b:int =0):
    """This is a function which takes two parameters a and b in integer and returns there sum s"""
    s = a+b
    return s


