x = ['mohan', 'dinesh', 'ravi', 'binson']

#  set comprehension
# add all record of x list  in y set using comprehension.
y = {each for each in x}

print(y, type(y))