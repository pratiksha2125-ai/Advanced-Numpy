import numpy as np

arr=np.array([[10,20,30],[5,70,60]])
new_arr=np.delete(arr,0,axis=0)
print(new_arr)