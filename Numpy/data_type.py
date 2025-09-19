
import numpy as np

a = np.array([1,2,3])
print(a)
print(a.dtype)

b = np.array([1,2,3],dtype="float")
print(b)
print(b.dtype)

c = np.array([1,2,3],dtype="complex")
print(c)
print(c.dtype)

a = np.array([[1,2,3],[4,5,6]],dtype="float")
print(a)
print(a.dtype)