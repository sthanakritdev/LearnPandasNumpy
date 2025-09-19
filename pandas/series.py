import pandas as pd
import numpy as np
# สร้าง series ด้วย pandas List เเละ Tuple 
data_ls = [10,20,'ninew',15.05,'มะละกอ',True]
data_tp = (10,20,'tuply','androide',20.05,False)
ps = pd.Series(data_ls)
ps_tp = pd.Series(data_tp)
print(ps)
print(ps_tp)

# สร้าง Series ด้วย numpy 
ndata = np.array([30,40,'xd',15.05,'มะละกอ',True])
ps_ls = pd.Series(ndata)
print(ps_ls)

# สร้าง serires แบบกำหนด index
items = np.array([30,40,50])
idx = [10,20,30]

ps = pd.Series(items,index=idx)

print(ps)

# สร้าง series จาก dictionary

dic = {'banana': 50 , 'apple' : 40 , 'mango' : 20}
ps = pd.Series(dic)
print(ps)
