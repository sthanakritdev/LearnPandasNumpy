import numpy as np

x = np.arange(1,10)
print(x)

index = np.array([1,5,7])
print(index)

print(x[index])

b =np.array([[1,2,3],[4,5,6],[7,8,9]])
print(b)
print(b[[0,2]])

print(b[[0,2],[2,0]])
print(b[[0,2],[1]]) 

b =np.array([[1,-2,3],[4,-5,-6]])
print(b[b<0])
print(b[b>0])

print(b[b<0]*2)