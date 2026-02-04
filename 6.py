v=[1,2,3,4,5]
print(list(map(lambda x:x+2,v)))
print(list(filter(lambda x:x%2==0,v)))
from functools import reduce
print(reduce(lambda x,y:x+y,v))
