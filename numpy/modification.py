# modification methods of numpy

# insertion in numpy array

import numpy as np
#for 1d array
arr = np.array([1,2,3,4,5,6])
new_arr = np.insert(arr,2,10)
print(new_arr)

new2d_arr = arr.reshape(2,3)
ins_element = np.insert(new2d_arr, 0, [2,3], axis =1 ) #axis 0 for row and 1 for column
print(ins_element)


# append in numpy array

arr = np.array([1,2,3,4,5,6])
# new_arr = np.append(arr,2)
# print(new_arr)

new2d_arr = arr.reshape(2,3)
print(new2d_arr)
app_element = np.append(new2d_arr,[[1],[2]],axis=1)
print(app_element)


#deletion in numpya array


new_array = np.delete(arr,3)
print(new_array)

new2d_arr = arr.reshape(2,3)
delete_arr =np.delete(new2d_arr,1,axis = 0)
print(delete_arr)



#concatenate two arrays 
arr1 = np.array([1,2,3])
arr2 = np.array([2,3,4])

new_Arr = np.concatenate((arr1,arr2))
print(new_Arr)

# # 2d concatenate

arr2d1 = np.array([[1,2,3],[2,3,4]])
arr2d2 = np.array([[3,2,3],[4,3,4]])

new2d = np.concatenate((arr2d1,arr2d2))
print(new2d)



#stacking in numpy 

stack_arr1 = np.array([1,2,3])
stack_arr2 = np.array([4,5,6])

horizen_Arr = np.hstack((stack_arr1,stack_arr2))
print(horizen_Arr)
new_Arr = np.vstack((stack_arr1,stack_arr2))
print(new_Arr)


#splitting the num array

split_arrray = np.array([1,2,3,4,5,6,7,8])

print(np.hsplit(split_arrray,2))
print(np.vsplit(split_arrray,3))    #need 2d array to split
