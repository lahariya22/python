x = [('ram', 99),('om',89),('golu',55),('ramesh',78)]
# dict comprehension create a dict from list of tuple.
y = {k:v for k,v in x}


print(y)