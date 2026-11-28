x = ['mohan', 'dinesh', 'ravi', 'binson']
# add only first letter of each name  of list x in capital letter to y list using comprehension.
#y = [each[0].capitalize() for each in x]
# or
y = [each[0].title() for each in x]
print(y)