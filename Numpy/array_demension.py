import numpy as np

# arr 0 dimension
# arr = np.array(1)
# print(arr)
# print(arr.ndim)

# ------------------------------------------
# array 1 dimension
a = np.array([1,2,3])

# ---------------------------------------
# array 2 dimension
b = np.array([[0,1,2],[3,4,5]])

print(b)
# ROW AND COLUMN
print(b[1][1])

# -----------------------------------------
# array 3 dimension
# depth 1
c = np.array([[[1,2,3],[4,5,6]]])
# depth 2  
cc = np.array([[[1,2,3],[4,5,6]],[[2,2,2],[3,3,10]]])
print(cc)
# Depth  ROW  COLUMN
print(cc[1][1][2])



