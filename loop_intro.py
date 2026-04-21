ex_str = "I love my India"
count = 0
# for char in ex_str:
#     print("found a charector", count, char)
#     count  = count + 1

# print(len(ex_str))

#while condition True
cnt = 0

# while cnt < len(ex_str):
#     print("found a charector", cnt, ex_str[cnt])
#     if ex_str[cnt] == "I":
#         print("I am I")
#     elif ex_str[cnt] == "i":
#         print("I am i inside elif")
#     else:
#         print("I am not I")
#     cnt +=1

# pass, continue, break statement in python

def bark():
    pass

ct = 0
for i in range(1,13):
    if i%2 == 0:
        ct+=1
        break
        print(i)
    else:
        ct+=1
        print(i**2)

print(ct, "count")

cnt_vowel = 0
cnt_cons = 0

vowels = ('a', 'e', 'i', 'o', 'u')

for char in ex_str:
    if char.lower() in vowels:
        cnt_vowel += 1
    elif char == ' ':
        continue
    else:
        cnt_cons += 1

print(cnt_cons, "consonants count", cnt_vowel, "vowels count")

res_dict = {}

for ch in ex_str:
    if ch in res_dict.keys():
        res_dict[ch] += 1
    else:
        res_dict[ch] = 1

print(res_dict)



