import numpy as np

#  นำเอาสมาชิก ข้อมูล ใน 2 กลุ่ม มารวมให้เป็น กลุ่มเดียว

a = np.array([1,2,3,4,5])
b = np.arange(5,12)

print(np.concatenate((a,b)))

c = np.concatenate((a,b))
print(c)

print(np.append(a,100))

a = np.append(a,500)
print(a)

b = np.array([[1,2],[3,4]])
print(np.append(b,[[10],[20]],axis=1))