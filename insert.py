
#  np.insert(array,index,value,asix=None)
#  array-original array
#  index-
# value
# axis
# axis=0,2d row wise
# 1 column wise

import numpy as np

arr=np.array([10,20,30])
new_arr=np.insert(arr,2,100)
print(new_arr)