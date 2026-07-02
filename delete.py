# np.delete(array,index,axis=none)
# axis=none deleting flatting array

# 
import numpy as np

arr=np.array([10,20,30])
new_arr=np.delete(arr,2,axis=None)
print(new_arr)