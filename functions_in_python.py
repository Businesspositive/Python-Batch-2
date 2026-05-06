def my_func():
    #we can write any logic here
    return "Hello I'm the first Func"

print(my_func())

def greet_a_name(name : str | None):
    greet_string = f"Hi {name}, Welcome To My class"
    return greet_string

print(greet_a_name(name = 12345))

def sum_two_nums(num1 : float = 0.0, num2 : float = 0.0):
    s = num1 + num2
    return s

print(sum_two_nums(2,num2 = 3))

def demon_args_kwargs(*args, **kwargs):
    print(args, "args")
    for ele in args:
        print(ele)
    print(kwargs, "K")
    for key, value in kwargs.items():
        print(key, value)


demon_args_kwargs(1,2,3,4,5, name = "Vj", profession = "Software Developer", age =31)

