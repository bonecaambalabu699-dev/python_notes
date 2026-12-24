class maths:
    def __init__(self,num1):
        self.num1 = num1
         
    
    def fun(self,n):
        return self.num1 + n

    @staticmethod
    def fun1(num1,n):
        print(num1+n)


a = maths(10)
b = a.fun(2)


a.fun1(b,2)