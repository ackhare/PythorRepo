'''
. Unlike a regular generator that only produces data, 

a coroutine acts as a consumer — it pauses execution at 
a yield point and waits to receive data sent to it from the outside.
'''

def print_name(prefix):
    print(f"Searching prefix: {prefix}")
    while True:
        name = (yield)
        print("init--->"+name)
        '''The key line is name = (yield). This is what makes it a
        coroutine rather than a regular function. When execution hits 
        this line, two things happen: the coroutine pauses and waits for
        a value to be sent to it. When a value arrives, it gets assigned 
        to name. The coroutine then checks if prefix appears in name,
        and if so, prints the name.'''
        if prefix in name:
            print('Final output')
            print(name)

# Instantiate the coroutine
corou = print_name("Welcome to")#no code is executed haere — it just creates a coroutine object. 


#first call will print this then
#It then enters an infinite while True loop, meaning the coroutine 
# is designed to keep running and accepting values indefinitely 
# until explicitly closed. 
# Start the coroutine
corou.__next__()
#This is often called "priming" the coroutine. Without this step, 
#calling .send() would raise a TypeError.

# Send values to the coroutine


'''The .send() method resumes the coroutine and injects a value at 
the yield point. The two send calls demonstrate the 
filtering behavior:'''
corou.send("Tutorialspoint")
corou.send("Welcome to Tutorialspoint")