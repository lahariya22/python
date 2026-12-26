x = [45, 67, 10, 21]

print(x, id(x))

# global function
# returns a new sorted list
y = sorted(x)

print(y, id(y))
print(x, id(x))