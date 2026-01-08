from math import ceil, floor

def karatsuba (x, y):
    if x < 10 and y < 10:
        return x*y

    n = max(len(str(x)), len(str(y)))
    m = ceil(n/2) #Escolhe o maior valor caso n seja ímpar

    x1 = floor(x / (10**m)) #Arredonda divisão para baixo, selecionando só os m elementos mais significativos
    x0 = x % (10**m)

    y1 = floor(y / (10**m))
    y0 = y % (10**m)

    z = karatsuba (x1+x0, y1+y0)
    x1y1 = karatsuba (x1, y1)
    x0y0 = karatsuba(x0, y0)

    xy = x1y1 * (10**(2*m)) + (z - x1y1 - x0y0)*(10**m) + x0y0
    return int(xy)
