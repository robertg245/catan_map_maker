import math
import random

golden = (1+math.sqrt(5))/2

def quad(a,b,c):
    dis = b**2 - 4*a*c
    if dis >= 0:
        r1 = (-b + math.sqrt(dis))/(2*a)
        r2 = (-b - math.sqrt(dis))/(2*a)
        return r1, r2
    else:
        real = -b/(2*a)
        img1 = math.sqrt(-dis)/(2*a)
        img2 = -img1
        r1 = complex(real, img1)
        r2 = complex(real, img2)
        return r1, r2

def within(num,lower,upper):
    if num <= upper and num >= lower:
        return True
    else:
        return False

# print(quad(-1,-1,-2))
