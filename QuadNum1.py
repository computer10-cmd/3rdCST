# Quardratic Equation using class
# Chapter 4 (Descriptive Q.1) Page 84

class Quardratic:
    # Constructor
    def __init__(self, a, b, c):
        d = b*b - 4*a*c
        if d<0 :
            print(d)
            print('The roots are imaginary')
        else:
            x1 = (-b+d**.5)/(2*a)
            x2 = (-b-d**.5)/(2*a)
            
            print('x1=',round(x1,2)) # Decimal Place 2
            print(f'x2= {x2:.3f}')

        
nums = Quardratic(5, 6, 3)
nums = Quardratic(2,5, 1)
