import numpy as np

zeros = np.zeros((2,3)) #np.zeros accpect tuples as argument
print("zeros: \n",zeros)

ones = np.ones((2,3))
print("ones :\n",ones)

const_value = np.full((2,3),5)      #syntax np.full((row,column),const_value)
print("constant value :\n",const_value)

sequence = np.arange((9))           #syntax np.arange((start,stop_exclusive,step))
print("sequential values: \n",sequence)


"""
    here to remember that......
    vector : 1D arrays
    matrix : 2D arrays
    tensor : 3D arrays  
    
"""