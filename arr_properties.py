import numpy as np

arr = np.array([[1,2,3],
                [4,5,6]])

print("Original Array: \n",arr)
print("Array (row,column) :\n",arr.shape)
print("Total elements of array :\n",arr.size)
print("Data type of the array :\n",arr.dtype)
print("Dimension of the array :\n",arr.ndim)
print("The transpose of original matrix is :\n",arr.T)

"""
    here to remember....
    All these are useful array properties, not methods.
    Hence they are not followed by parethesis ()
"""