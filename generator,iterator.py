# l=[1,4,5,"helo","kashav",2+5j]
# l=iter(l)
# print(next(l))
# print(next(l))
# print(next(l))
# print(next(l))
# print(next(l))
# print(next(l))
def all_fun(a,b,c,d):
    def add(a,b):
        return a+b
    yield add(a,b)
    def mult(a,b):
        return a*b
    yield mult(c,d)
    def greed(name,last_name):
        return name,last_name
    yield greed ("pradeep","B")         #change print method to yield is a keyword
obj=all_fun(2,4,5,8)
print(next(obj))
print(next(obj))
print(next(obj))