import numpy as np
# linspace 1 dimention
# กำำหนดช่วง ด้วย ระยะที่เท่าๆกัน ตามช่วงที่กำหนด เหมาะ Pot graph

# np.linspace((start , stop ,n))
print(np.linspace(1,10))

print(np.linspace(1,5,4))

print(np.linspace(1,5,endpoint=True))

# arrange
# np.arange(start,stop,step,dtype)
print(np.arange(10))
print(np.arange(1,10,2))
print(np.arange(1,10,dtype="complex"))
print(np.arange(1,10,2,dtype="complex"))


# arrange random

a = np.random.random((2,2))
print(a)
print(np.random.random((5,5)))

