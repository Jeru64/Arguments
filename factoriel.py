def factoriel(x):
    '''this is a recursive function to find the factoriel of a integer'''
    if x==0 or x==1:
        return 1
    else:
        return x*factoriel(x-1)
print(factoriel.__doc__)
print("the factoriel of 0:",factoriel(0))
print("the factoriel of 1:",factoriel(1))
print("the factoriel of 2:",factoriel(2))
print("the factoriel of 5:",factoriel(5))
print("the factoriel of 10:",factoriel(10))