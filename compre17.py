x = [34, 78, 23, 56, 44, 90, 121, 68, 22, 64, 8, 38, 25, 79, 10, 30]
# add only those numbers which are less than 50 in y list using comprehension.
# if statment  write after for loop in list comprehension
y = [next for next in x if next > 50]

print(y)

# for next in x:
#     if next < 50:
#         y.append(next)

# print(y)