import numpy as np

og_arr = np.array([1,2,3,4,5,6,7,8,9])
print("The original array: ",og_arr)

#fancy indexing
indices = [0,3,5]
print("Printing specific elements using fancy indexing:\n",og_arr[indices])

#implementing conditions using where
conditioned_arr = np.where(og_arr%2==0,"Even","Odd")
print("Odd and even positions using where():\n",conditioned_arr)

