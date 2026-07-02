import numpy as np

arr=np.array([[10,20,30],[5,70,60]])
new_arr=np.insert(arr,1,[6,7,80],axis=0)
print(new_arr)