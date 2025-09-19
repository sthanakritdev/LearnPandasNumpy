import numpy as np

# การเข้าถึง ข้อมูลสมาชิก ภายใน array ในรูปแบบของ slice การทำงานคล้ายๆ List สามารถ ระบุช่วง ภายในลิสที่เราต้องการทราบค่าได้ array ก็เช่นเดียวกัน


# slice 1 dimension
a = np.arange(1,11)
print(a)
print(a[2])
print(a[:])
print(a[2:])
print(a[:5])
print(a[2:6])
# step up 2
print(a[2:9:2])
print(a[::2])

#slice 2 dimention
print('-----------------------------------------------------------------')

b = np.array([[1,2,3],[4,5,6],[7,8,9]])
print(b)
# x[row,col]
# x[start,end,step,start,end,step]
print(b[:,:])
print(b[1:,1:])
print(b[1:,:])

print(b[:2,:])
print(b[:2,2:])

print(b[1:2,1:2])

print(b[::2,:])
print(b[1:2:,:])

print(b[::,::2])
print(b[::,1:2:])