import numpy as np

arr = np.arange(9)              #starts from 0 to 8, total elememts 9
print("Original array: \n",arr)

reshaped = arr.reshape((3,3))
print("Reshaped array : \n",reshaped)

print("This is 1D view of the reshaped array using ravel(): \n",reshaped.ravel())

flattened = reshaped.flatten()
print("This is a flatten copy of the reshaped array: \n",flattened)