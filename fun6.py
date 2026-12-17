def aaa():
    print('---- A')

def bbb():
    print('---- B')
    ccc()

def ccc():
    print('---- C')
    aaa()

bbb()