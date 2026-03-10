def my_function(x):
   print("The number is=",x)
def my_decorator(some_function,num):
   def wrapper(num):
      print("Inside wrapper to check odd/even")
      if num%2 == 0:
         ret= "Even"
      else:
         ret= "Odd!"
      some_function(num)
      return ret
   print ("wrapper function is called")
   return wrapper

no=10
my_function = my_decorator(my_function, no)
print ("It is ",my_function(no))

'''

my_function() is a simple utility function that accepts a 
parameter x and prints it to the console. 
This is the base function that will be enhanced by
wrapping it with additional logic.
wrapper function is called   ----> wrapper function is first called and then on return internal function is called 
Inside wrapper to check odd/even
The number is= 10
It is  Even
'''
