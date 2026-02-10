import numpy
l1=numpy.array([1,2,4,5,6])
print(type(l1))
# Traverse an array 
for i in l1:
    print(i)

# update an array 
l1[4]=40
for i in range(len(l1)):
    print(l1[i])