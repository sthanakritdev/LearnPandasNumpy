import numpy as np

a = np.array([1,2,3,4,5,6],dtype="complex")
b = np.array([[1,2,3],[4,5,6],[7,8,9]])

# ndim how many dimention
print(a.ndim)
print(b.ndim)

# dtype check data type 
print(a.dtype)
print(b.dtype)

# บ่งบอกลักษณะของ array
# 1 dimention ? column
print(a.shape)
# ? row ? column
print(b.shape)


#how size of array
print(a.size)
print(b.size)

# 1 byte = 8 bit
print(a.itemsize)
