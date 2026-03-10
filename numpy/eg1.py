import numpy as np
import pandas as pd
#Vectorization  Vectorization means performing operations on entire 
# arrays at once instead of using loops.
a = np.array([1,2,3,4])
b = np.array([10,20,30,40])

result = a + b
print(a * b)
print(result)
print(2*a)
#[2 4 6 8]

#Dot Product (Very Important)

#The dot product measures similarity between vectors.
print(np.dot(a, b))#300

#Matrix multiplication:
A = np.array([[1,2],[3,4]])
B = np.array([[5,6],[7,8]])
'''
[[19 22]
 [43 50]]
'''

print(A @ B)




a = np.array([[1,2,3],[4,5,6]])

print(a.shape) #(2, 3)
print(a.ndim)#2
print(a.size)#6


a = np.array([1,2,3,4,5,6])
print("transpose")
print(a.T)#Transpose 1d array will be same as it is 
print(A.T)
'''
[[1 3]
 [2 4]]
'''

#This Python line reshapes a into a structure with 2 rows and 3 columns, 
# then prints the result. It is commonly used with a NumPy array
print(a.reshape(2,3))
'''
[[1 2 3]
 [4 5 6]]
'''
#Below is usefu in statstics
print("stats")
a = np.array([1,2,3,4])

print(np.mean(a))#25
print(np.sum(a))#10
print(np.max(a))#4
print(np.sum(a, axis=0))#10
#np.sum(a, axis=0) computes the sum of a NumPy array a along axis 0, which means it 
# collapses the rows and sums down each column.



#Array Creation Methods

print("Array Creation Methods")
print(np.zeros((2,3)))

'''
[[0. 0. 0.]
 [0. 0. 0.]]
'''

print(np.ones((3,3)))
'''
[[1. 1. 1.]
 [1. 1. 1.]
 [1. 1. 1.]]
'''
print(np.arange(10))
#[0 1 2 3 4 5 6 7 8 9]
print(np.linspace(0,1,5))
#This Python line generates 5 evenly spaced numbers between 0 and 1, then prints them. 
#[0.0, 0.25, 0.5, 0.75, 1.0]
#This is useful when sample points are needed at regular intervals, 
# such as in plotting, simulation, or numerical calculations.



arr = np.array([11, 12, 13, 14, 15, 16]) 
res_arr = np.array_split(arr, 3) 
print(res_arr)
#[array([11, 12]), array([13, 14]), array([15, 16])]




#using numpy with pandas

data = np.array([[11, 12, 13], [14, 15, 16], [17, 18, 19]])

# creating a data frame from the numpy array
df = pd.DataFrame(data, columns=['A', 'B', 'C'])

print("DataFrame from NumPy Array:")
print(df)
'''
DataFrame from NumPy Array:
    A   B   C
0  11  12  13
1  14  15  16
2  17  18  19
'''


#Multi array Indexing 

# multi-dimensional array
arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

# first and third rows
row_indices = np.array([0, 2])
print(arr[row_indices])
# second and third columns  
col_indices = np.array([1, 2])  
print(arr[col_indices])
