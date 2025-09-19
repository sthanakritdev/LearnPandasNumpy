import numpy as np

# เเปลง array หลายๆ dimension ไปสู่ 1 dimention


a = np.array([[1,2],[3,4],[5,6]])

a.flatten()
print(a)
print(a.flatten())


b = a.flatten()
print(b)

# ravel สมาชิกจะถูก link กัน เมื่อมีการเปลี่ยนเเปลงข้อมูลจะถูกเปลียนตามกันไปด้วย 
c = a.ravel()
c[0] = 5

print(a)
print(c)