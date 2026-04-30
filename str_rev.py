# string reverse using function

def str_rev(str):
    s = ''
    index = len(str)

    while index>0 :
        s+= str[index-1]
        index -= 1

    return s

print(str_rev('hello'))