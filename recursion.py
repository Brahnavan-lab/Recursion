n = int(input("Give me a random number"))
def sum_of_natural_numbers(n):
    if n==1:
        return(1)
    else:
        return(n+sum_of_natural_numbers(n-1))
    
x = sum_of_natural_numbers(n)
print(x)