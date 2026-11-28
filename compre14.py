x = ['mohan', 'dinesh', 'ravi', 'binson']
# add only last letter of each name  of list x in capital letter to y list using comprehension.
y = [each[-1].title() for each in x]
#or
#y = [each[-1].capitalize() for each in x]

print(y)