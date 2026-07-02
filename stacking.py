
# multiple arraye to combine vertical or horizonatal
# vstack() row wise
# hstack () column wise
import numpy as np

arr1=np.array([10,20,30])
arr2=np.array([1,2,3])
# new=np.vstack((arr1,arr2))
new=np.hstack((arr1,arr2))

print(new)