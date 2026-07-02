
# np.concatenate((array1,array2),axis=0)
# axis=0 vertical
# axis=1 horizonatal

import numpy as np

arr1=np.array([10,20,30])
arr2=np.array([1,2,3])
new=np.concatenate((arr1,arr2))
print(new)