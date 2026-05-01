#return functions

"""def sum(a,b):
    return a+b
print(sum(10,20))"""


def sum(a,b):
    add=a+b
    sub=a-b
    mul=a*b
    return add,sub,mul
add,sub,mul=sum(10,20)
print(add,sub,mul)    