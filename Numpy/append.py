import numpy as np

# insert สามารถ ระบุ index ทื่จะ เเทรกได้ 

a = np.array([1,2,4,5,7])
print(np.append(a,40))
print(np.insert(a,1,100))
# 2 ตำเเหน่ง
print(np.insert(a,(1,3),100))

print('---------------------------------------------------------')
# insert 2 dimention

b = np.array([[1,2,],[3,4]])
print(np.insert(b,1,100,axis=0))
print(np.insert(b,1,50,axis=1))

print(np.insert(b,1,[10,20],axis=0))

print('---------------------------------------------------------')
# delete member in array

c = np.arange(1,11)
print(np.delete(a,2))

c = np.arange(1,13).reshape(4,3)
print(c)
print(np.delete(c,2,axis=0))


# split

d = np.arange(1,21)
print(np.split(d,4))

d = d.reshape(5,4)
print(d)
# มันจะสลับกัน เเนวตั้งเเนวนอนสลับกัน
print(np.hsplit(d,4))

print(np.vsplit(d,5))
