x = ['mohan', 'dinesh', 'ravi', 'binson', 'vishwajeet', 'om', 'dhananjay', 'ram']
# add only those names which have more than 5 letters in y set with first letter in capital letter by using comprehension
#  set comprehension
y = {each.title() for each in x if len(each) > 5}

print(y, type(y))
