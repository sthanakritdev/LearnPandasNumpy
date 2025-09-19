import numpy as np
#  matrix zero
a = np.zeros(5)
print(a)

a = np.zeros((3,3))
print(a)

a = np.zeros((3,3),dtype="int")
print(a)

# one matrix
a = np.ones(10)
print(a)
print(np.ones((3,3),dtype="int"))

# matrix ค่่่าคงที่ full
# size , number?
a = np.full(5,10)
print(a)

# size(row,column) , number
a = np.full((3,3),7)
print(a)
print(np.full((3,3),2))

# empty
print(np.empty([3,4]))

# identity array แบบเส้นแทยงมุม

# 1 เเทยง มุม 
print(np.identity(4))

print(np.eye(5))
print(np.eye(3,4))

# ตำเเหน่งเริ่มต้นของ k เริ่มที่ 0 
print(np.eye(5,k=1))
print(np.eye(5,k=-1))