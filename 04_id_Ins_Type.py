x = 10
y = x

# print(type(x))
print(id(x) == id(y))
print(isinstance(x, int))
print(isinstance(x, (str, float, int)))