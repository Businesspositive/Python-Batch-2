#list is a mutable data type
# a list can contain Hetrogenous data types
test_list = ["Vishwajeet", 1, 2,3,[4, 5, 6]]

# print(type(test_list))
# print(dir(test_list))

emp_list = []
#apend method in lists
emp_list.append("Hello")
# print(emp_list)
emp_list.append("India")
# print(emp_list)
emp_list.append([44,55,66])
# print(emp_list)
# emp_list.clear()
# print(emp_list)
#Copy method oin list
emp_copy = emp_list.copy()
# print(emp_copy)
emp_copy.append(6.7)

# print(emp_list, "original")
# print(emp_copy, "copy")

cnt_list = [1,2,3,2,3,4,4,6,2]

# print(cnt_list.count(2))

#extend method in a list

cnt_list.extend([7,8,9])
print(cnt_list)

merged_list = cnt_list + [10,11,12]
print(merged_list)

idx_10 = merged_list.index(2,4,9)
print(idx_10)

merged_list.insert(0, 100)

print(merged_list, "after insertion")

merged_list.pop(2)
print(merged_list, "after poping index 2")

merged_list.pop()
print(merged_list, "pop without index")

merged_list.remove(10)
print(merged_list, "list after remove")

# reversed_list = merged_list.reverse() can't be assigned into a variable
merged_list.reverse()
print(merged_list, "list after reversal")

merged_list.sort(reverse=False)
print(merged_list, "sorted list in asc")

merged_list.sort(reverse=True)
print(merged_list, "sorted list in desc")

concated_list = merged_list.__add__([200, 100, 300])

print(concated_list, "list after adding")

print(concated_list[1:11:2])

# print(set(concated_list))

print(max(concated_list), min(concated_list))

min_num = float('inf')
max_num = float('-inf')

for num in concated_list:
    if num < min_num:
        min_num = num
    if num > max_num:
        max_num = num

print(min_num, max_num)

print(sum(concated_list), "sum")

list_sum  = 0

for ele in concated_list:
    list_sum += ele

print(list_sum)

print(list(set(concated_list)))

# [1, 2, 3, 100, 4, 6, 7, 8, 9, 200, 11, 300]

uni_list = []
for num in concated_list:
    if num not in uni_list:
        uni_list.append(num)

print(uni_list)
