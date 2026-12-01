x = [34, 78, 23, 56, 44, 90, 121, 68, 27, 64, 9, 38, 25, 79, 10, 30]

print(x)
# add only those numbers which are less than 50 and odd in y list using for loop.
y = [] 

print(y)

for next in x:
    if next < 50 and next % 2 == 1:
        y.append(next)

print(y)