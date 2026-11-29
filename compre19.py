x = [34, 78, 23, 56, 44, 90, 121, 63, 27, 64, 9, 38, 25, 79, 10, 30]
# add only those numbers which are less than 50 and odd in y list using comprehension.
print(x)

y = [each for each in x if each > 50 and each % 2 == 1] 

print(y)