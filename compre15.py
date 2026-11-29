x = ['mohan', 'dinesh', 'ravi', 'binson']

y = []

print(y)
# add only last letter of each name  of list x in capital letter to y list using for loop.
for each in x:
    #y.append(each[-1].capitalize())
#or
    y.append(each[-1].title())
print(y)