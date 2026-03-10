array = [1, 2, 3]
result = list(map(lambda x: x ** 2, array))

'''
This line of code transforms an array by squaring each of its elements and 
storing the results in a new list called result.

The map() function applies a given operation to every item in the array. 
In this case, the operation is defined by a lambda function lambda x: x ** 2, 
which is an anonymous function that takes one parameter x and returns its square (x raised to the power of 2).

The map() function returns a map object (an iterator), so list() is used to 
convert this iterator into an actual list that contains all the squared values. 
The original array remains unchanged, while result holds the new list of squared numbers.
'''

print(result)