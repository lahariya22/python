def aaa():
    print('---- X')

def bbb():
    ccc()
    print('---- M')

def ccc():
    aaa()
    print('---- Z')

bbb()