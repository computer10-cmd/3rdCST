
# Findout the maximum between 3 integer number using class
# Chapter 4 (Descriptive Q.2) Page 85
class Max3Num:
    # Constructor
    def __init__(self, a, b, c):
        if a>b and a>c :
            print('A is maximum')
        elif b>c :
            print('B is maximum')
        else:
            print('C is maximum')


nums = Max3Num(10, 20, 15)
