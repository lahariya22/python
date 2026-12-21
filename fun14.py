# x = [3, 5, 8, 1, 2, 8, 9, 3, 6, 4, 7, 0]

# x = {'om', 'ram', 'jatin', 'vibhav'}

# x = {'name': 'ram', 'phone': '7898579690', 'age': 12, 'college': 'JEC', 'Degree': 'BTech'}

# x = 'vishwajeet'

x = 90

# print(len(x))

def length(a):
    count = 0
    for each in a:
        count += 1

    return count

print(length(x))