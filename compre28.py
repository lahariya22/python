x = ['mohan', 'dinesh', 'ravi', 'binson', 'vishwajeet', 'om', 'dhananjay', 'ram']

#  set comprehension
y = {each.title() for each in x if len(each) > 5}

print(y, type(y))
