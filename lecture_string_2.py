from lecture_1 import sum_func
str_1 = "Hi My name is Tanvi, My friend's name is X"
str_2 = 'I am Aditya'
str_3 = """I am a triple 
quoted string"""

"""
Lets learn about string.
its a really interesting data type in python
"""
# print(str_1)
# print(str_2)
# print(str_3)

# indexing in strings
# print(str_1[4])
# print(str_2[-5])

# slicing in string str[start:stop:step(optional)]
str_sliced = str_2[3:7]
str_sliced_step = str_1[1:10:2]
# print(str_sliced)
# print(str_sliced_step)

#methods in string
#strip method

text = "    MY name is Vishwajeet     "
striped_string = text.strip()
# print(text)
# print(striped_string)

# universal in python

# print(dir(text))

#capitalize method in string

capitalized_string = text.capitalize()
case_fold_string = text.casefold()
count_of_char = text.count('name') #case sensative
encoded_string = text.encode()
ends = striped_string.endswith('jeet') #case sensative 
start = striped_string.startswith('M') #case sensative
idx_char = text.find('M') #returns fisrt occurance index

#formatting in string
years = '7'
formatted_string = "I am a python Developer and I am Having {years} of experience." \
" My colleague name is {name}"

result_str = formatted_string.format(years = '7', name = 'Yash')

formatted_string_1 = "I am a python Developer and I am Having {0} of experience." \
" My colleague name is {1}"

result_str_1 = formatted_string_1.format('7', 'Yash')

# print(result_str_1)

alnum_str = "vish1234"  # if string is alphabatical or numeric or a mix of both it will return True else false


# print(alnum_str.isalnum())

print(dir(alnum_str))

str_list = ["Hi", "my", "name", "is", "James Bond"]

str_from_list = ' '.join(str_list)

upper_str = "VISH"
# print(upper_str.lower())

test_str = "Hello"
new_str = test_str.replace('H', 'Y')
# print(new_str.rfind('l', -3))


text_list = str_from_list.split(' ')

multi_line_str = """Hi this is a python developement course and
it is focused on machine learning with python.
I'm goint to learn it in an interactive way.
"""

multi_list = multi_line_str.splitlines()

print(multi_list, "string from list")






