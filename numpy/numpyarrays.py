# # Creating numpy arrays
import numpy as np

# numpy_array = np.array([1,2,3,4,5,6])

# print(numpy_array)


# # types of arrays in numpy 
# # 1. zero dimensional numpy_array

# zerod_array = np.array(10)
# print (zerod_array)
# print(zerod_array.ndim)  # tell us dimension of array

# #2. one dimensional array

# oned_array = np.array([1,32,45,67])
# print(oned_array)
# print(oned_array.ndim)


# #3. Two dimensional array

# twod_array = np.array([[1,2,3],  # cant be like 3x4 it is only in square
#                       [5,6,7]])
# print(twod_array)
# print(twod_array.ndim)


# #4. 3d arrrays

# threed_array = np.array([
#                          [
#                          [1.2,2,3],
#                          [3,4,5]],
#                              [    
#                              [6,7,8],
#                              [3,4,9]
#                              ]
#                              ]
#                          )
# print(threed_array)     
# print(threed_array.ndim) 
# print(threed_array.shape)   # arr.shape --> give shape of array                     diffrent properties 
# print(threed_array.size)     # arr.size --> give element in array                   of numpy arrays
# print(threed_array.dtype)    # this gives type of data stored in numpy array
# int_arr = threed_array.astype(int)
# print(int_arr)


# Create arrays using numpy functions
# 1. function

# zeros_array = np.zeros(5)  # create the array whose each element is zero
# zeros2d_array = np.zeros((2,3,2)) # take input as a tuple # also multi dimensional array supports
# print(zeros2d_array)


# ones function

# ones_array = np.ones(3)
# ones2d_array = np.ones((2,3,2)) # take input as a tuple # also multi dimensional array supports
# print(ones2d_array)


#empty function

# empty_array = np.empty(4)
# print(empty_array)


# Arange function 
# arange_func = np.arange(1,10,2) # range(start,stop,step)
# print(arange_func)



# identity matrix

# eye_func = np.eye(4)
# print(eye_func)

#full function

full_fuction = np.full((2,3,2),7)
print(full_fuction)