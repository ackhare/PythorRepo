def multiplier(a):  
   # Nested function with second number   
   print('method up')
   def multiply(b):
      # Multiplication of two numbers  
      print("calling inner function")
      return a * b 
   print('method in')
   return multiply   

# Assigning nested multiply function to a variable  
multiply_second_number = multiplier(5)  
# Using variable as high order function  
Result = multiply_second_number(10)  
# Printing result  
print("Multiplication of Two numbers is: ", Result) 

#output --> 
'''
method up
method in
calling inner function
Multiplication of Two numbers is:  50
'''
