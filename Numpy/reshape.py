import numpy as np
# reshape and resize เปลี่ยนเเปลง รูปแบบข้อมูล
a = np.arange(0,10)

print(a.reshape((2,5)))

b = a.reshape((2,5))
print(b)


a.resize((2,5))
print(a)