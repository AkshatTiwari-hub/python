add=lambda x,y:x+y
print(add(10,20))

num=[1,2,3,4,5,6,7]
sq=list(map(lambda x:x**2,num))
print(sq)


nums=[1,2,3,4,5,6,7,8,9,80]
n=list(filter(lambda x:x%2==0,nums))
print(n)

from functools import reduce
nu=[1,2,3,4,5]
pro=reduce(lambda x,y:x*y,nu)
print(pro)

import math as m
print(m.sqrt(25))
print(m.sin(30))