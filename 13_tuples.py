point = (4, 7)
try:
    point[0] = 10
except TypeError as e:
    print('Error:-',e)
x, y = point    
print(x, y)

def min_max(values):
    return min(values), max(values)
low, high = min_max([1, 2, 3, 4, 5])
print(low, high)


