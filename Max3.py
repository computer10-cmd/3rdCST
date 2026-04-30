
# Findout the maximum between 3 integer number using class
# Chapter 4 (Descriptive Q.2)
class Max3Num:
    # Constructor
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def maximum(self) :
        return max(self.a, self.b, self.c)


# if __name__ == "__main__":
#     nums = Max3Num(10, 20, 15)
#     print("Maximum:", nums.maximum())

nums = Max3Num(10, 20, 15)
print("Maximum:", nums.maximum())