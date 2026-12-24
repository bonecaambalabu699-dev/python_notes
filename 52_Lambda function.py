def double(x):
    return x*2
print(double(5))


# it is used when we wamt to make function in one line or to use function as arguement
double = lambda x: x*2 # in lambda function we use function as variable
cube = lambda x: x*x*x
mean = lambda x,y: (x+y)/2
print(double(5))
print(cube(5))
print(mean(5,6))