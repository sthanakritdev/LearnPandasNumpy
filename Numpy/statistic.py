import numpy as np

a= np.array([10,30,50,60,20,30])

print(a.sum())
print(a.prod())
print(a.mean())
print(a.max())
print(a.min())
print(a.argmax())
print(a.argmin())


b = np.array([[92,30,40],[115,52,60],[22,77,44]])

print(b)
# ตามแกน x or y axis 1=y x = 0 
print(np.min(b,axis=1))
print(np.min(b,axis=0))

print(np.max(b,axis=1))
print(np.max(b,axis=0))