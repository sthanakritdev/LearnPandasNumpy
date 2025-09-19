import numpy as np

# เปลี่ยนเเกน จากเเกนเเนวตั้งให้กลายเป้นแนวนอน ซึ่งมักใช้กับ arrray 2 dimention

a = np.array([[1,2,3],[2,3,4]])
print(a)
print(a.transpose())

b = a.transpose()

print(a)
print(b)

print(a.shape)
print(b.shape)