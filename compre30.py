x = [('ram', 99),('om',89),('golu',55),('ramesh',78)]

y = {}

for each in x:
    n, m = each
    # y.setdefault(n, m) 
    y[n] = m

print(y)