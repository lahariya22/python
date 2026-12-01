x = [12, 45, 78, 34, 56, 19, 8, 88]
#comprehension not create tuple

# y = [each for each in x if each % 2 == 1]
y = (each for each in x if each % 2 == 1)

print(x)
print(y)

# <generator object <genexpr> at 0x00000238BE98B510>