import numpy
l1 = numpy.array([1, 2, 4, 5, 6, 1, 4, 5])
n = len(l1)
printed = set()

for i in range(n):
    for j in range(i + 1, n):
        if l1[i] == l1[j] and l1[i] not in printed:
            print(l1[i])
            printed.add(l1[i])