import numpy as np 

a = np.arange(1,6)
print(a)

print(a+2)
print(a-5)
print(a*2)
print(a**2)
print(a/2)
print(a%3)

# + - &* % array size ต้องเท่ากัน
b = np.arange(1,5)
c = np.arange(1,5) 
print(a.shape)
print(b.shape)

print(c+b)

x = np.array([[1,2,3],[4,5,6]])
y = np.array([[7,8,9],[10,11,12]])

print(x+y)
print(x-y)
print(x*y)