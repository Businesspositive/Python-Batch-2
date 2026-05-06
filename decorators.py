def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Before execution")
        result = func(*args, **kwargs)
        print("After execution")
        return result
    return wrapper

@my_decorator
def say_hello():
    print("Hello")

@my_decorator
def say_hi():
    print("Hi")

# say_hello()
# say_hi()

def mul_decorator(func):
    def wrapper(**args):
        print("before sum")
        result = func(**args)
        print("after sum")
        return result
    return wrapper


@mul_decorator
def sum_num(num1,num2):
    s = num1 + num2
    return s

print(sum_num(num1 = 4,num2 = 5))





