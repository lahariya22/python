def aaa():
    print('---- X')

def bbb():
    print('---- E')
    ccc()
    print('---- M')

def ccc():
    print('---- A')
    aaa()
    print('---- Z')


print('---- Q')
bbb()
print('---- K')