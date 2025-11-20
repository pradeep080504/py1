def decorator_fun(fun):
    def inner(*parm):
        print("hey i am excution before the function")
        print(fun(*parm))
        print("hey you excution function")
    return inner

def greed(name,address):
    return f"hi i am {name} from {address}"

def add(a,b,c=12):
    return a+b+c
@decorator_fun
def get_total(*number):
    return sum(number)

print(greed("pradeep",17))
print(add(12,34))
print(get_total(2,3,4,5))