import numpy as np

og_arr = np.arange(1,13)
print("Original array: ",og_arr)

#slicing : more similiar to the list slicing,indexing,negative indexing
sliced_arr = og_arr[2:9]
print("Sliced the original array: ",sliced_arr)

#sotring
arr_to_sort = np.array([[9,6,4],[7,8,3]])
print("This is an unsorted array:\n",arr_to_sort)
print("Sorting columwise (axis=0):\n",np.sort(arr_to_sort,axis=0))
print("Sorting rowwise (axis=1) or if axis not provided:\n",np.sort(arr_to_sort,axis=1))

#filter : numpy allows to evaluate expressions
even_num = og_arr[og_arr % 2 == 0]
print("Filtering even numbers of original array: ",even_num)

mask = og_arr % 2 != 0
print("--------",mask)
print("Printing oddds using mask",og_arr[mask])

#adding and removing
ones = np.ones((1,12))
print("Adding one to each element of original array:\n",og_arr+ones)

while True:
    i = 3
    if og_arr.size == 3:
        break
    og_arr = np.delete(og_arr,i)
print("Deleted elements after 3: ",og_arr)

conc = np.array([4,5,6])
concatenated = np.concatenate((og_arr,conc))
print("After Concatening :",concatenated)

new_row = np.array([6,9,8])
with_new_row = np.vstack((og_arr,new_row))
print("Added new row to :\n",with_new_row)

new_col = np.array([[1],[7]])
with_new_col = np.hstack((with_new_row,new_col))
print("Added new column to earlier one:\n",with_new_col)
