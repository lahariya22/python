def pro(a, b):
    print(a, b, 'hello')

# pro(12)
# TypeError: pro() missing 1 required positional argument: 'b'

# pro()
# TypeError: pro() missing 2 required positional arguments: 'a' and 'b'

# pro(12, 34, 56)
# TypeError: pro() takes 2 positional arguments but 3 were given

pro(45, 89)