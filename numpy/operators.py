# diffrent operators used in numpy
import numpy as np 




# sum_op = (num_array + 2)
# diff_op = (num_array -2)
# mul_op = (num_array * 2)
# power_op = (num_array ** 2)
# mod_op = (num_array % 2)
# divi_op = (num_array / 2)
# floor_op = (num_array // 2)

# print(sum_op)
# print(diff_op)
# print(mul_op)
# print(power_op)
# print(mod_op)
# print(divi_op)
# print(floor_op)



# Aggregate function 

# print(np.sum(num_array))
# print(np.min(num_array))
# print(np.mean(num_array))
# print(np.median(num_array))
# print(np.max(num_array))
# print(np.argmax(num_array))
# print(np.argmin(num_array))
# print(np.var(num_array))


# indexing and slicing 

# print(num_array[0])
# print(num_array[-1])


 
#slicing           array[start:end:step]
# print(num_array[1:4])
# print(num_array[1:])
# print(num_array[:4])
# print(num_array[::-1])
# print(num_array[1::2])

#fancy indexing

# print(num_array[[2,3,4]])

#filter 

# print(num_array[num_array > 4])
# arr = np.array([10, 20, 30, 40, 50, 60])
# result = arr[(arr > 20) & (arr < 50)]
# print(result)


#universal function
# num_arr = np.array([4,9,16,25])
# print(np.sqrt(num_arr))
# print(np.square(num_arr))
# print(np.exp(num_arr))
# print(np.log(num_arr))
# print(np.sin(num_arr))
# print(np.cos(num_arr))
# print(np.abs(num_arr))
# print(np.round(num_arr))



# Reshaping and flatten and ravel

# num_array = np.array([1,2,3,4,5,6,7,8])
# threed_reshape = num_array.reshape(2,2,2)
# print(threed_reshape)

# flatten of array
# new_arr = threed_reshape.flatten()      # independent copy return karta hai 
# print(new_arr)


# Ravel of the array
# ne_arr = threed_reshape.ravel()   # speed and less memory use
# print(ne_arr)