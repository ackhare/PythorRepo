'''
This code builds a coroutine pipeline with three stages: a source (producer), 
a filter (pattern_filter), and a sink (print_token). 
The idea is that data flows one token at a time through connected coroutines,
similar to a Unix-style pipe.
'''

'''
Source--->producer is a regular function. It splits the input sentence by spaces, then sends 
each token into the next coroutine using .send(token). After all tokens are sent,
it calls .close() on the next coroutine to signal that no more data is coming. 
That close signal is important because it lets downstream coroutines finish cleanly.
'''

def producer(sentence, next_coroutine):
   '''
   Splits the input sentence into tokens and sends them to the next coroutine.
   '''
   tokens = sentence.split(" ")
   for token in tokens:
      next_coroutine.send(token)#will send to pattern filter
   next_coroutine.close()
'''
FILTER-->pattern_filter is a coroutine that waits for tokens at token = (yield). 
For each token, it checks whether the substring pattern (default "ing")
is present. Matching tokens are forwarded to the next coroutine. 
When producer closes this coroutine, a GeneratorExit is raised, which is 
caught to print a completion message and to close the downstream coroutine as well. 
This is how shutdown propagates through the pipeline.
'''
def pattern_filter(pattern="ing", next_coroutine=None):
   '''
   Filters tokens based on the specified pattern and sends matching tokens to the
   next 
   coroutine.
   '''
   print(f"Searching for {pattern}")
   try:
      while True:
         token = (yield)
         if pattern in token:
            next_coroutine.send(token)#will sent to print token
   except GeneratorExit:
      print("Done with filtering!!")
      next_coroutine.close()
'''
SINK---->print_token is the final coroutine (sink). It receives tokens and prints them. 
On close, it catches GeneratorExit and prints its own completion message. 
This stage does not forward anything further.
'''
def print_token():
   '''
   Receives tokens and prints them.
   '''
   print("I'm the sink, I'll print tokens")
   try:
      while True:
         token = (yield)
         print("print_token")
         print(token)
   except GeneratorExit:
      print("Done with printing!")

# Setting up the pipeline
pt = print_token() #print_token() is created, returning a generator object (pt)
pt.__next__()#pt.next() runs print_token until its first yield:It prints "I'm the sink, I'll print tokens" and then waits for incoming tokens.
'''
Before sending values, both coroutines are primed with .__next__() so execution 
advances to the first yield. Without priming, .send(token) would fail on an
unstarted coroutine. With the given sentence and default pattern "ing", the 
token welcoming is printed, along with startup and shutdown messages from the 
filter and sink.

A subtle gotcha is sentence.split(" "): it only splits on spaces and keeps 
punctuation attached (for example, "Career!!!" remains one token).
'''

pf = pattern_filter(next_coroutine=pt)#pattern_filter(next_coroutine=pt) is created, returning 
#another generator (pf).
pf.__next__()#pf.next() runs pattern_filter until its first yield:
#It prints "Searching for ing" and then waits for tokens.


#For each token, producer calls pf.send(token):
#pattern_filter receives the token at token = (yield).
#pattern_filter checks if "ing" is in the token:
#If yes, it forwards the token to sink using pt.send(token).
sentence = "Tutorialspoint is welcoming you to learn and succeed in Career!!!"
producer(sentence, pf)
#sink receives forwarded token and prints:
#"print_token"
#then the token value (here: welcoming).


'''
After producer sends all tokens, it calls pf.close().
pf catches GeneratorExit, prints "Done with filtering!!", then calls pt.close().
pt catches GeneratorExit and prints "Done with printing!".
Program ends cleanly.
'''

'''
I'm the sink, I'll print tokens--->print_token
Searching for ing--->pattern_filter
print_token-->print_token
welcoming---> print_token
Done with filtering!!---> pattern_filter
Done with printing!---->print_token
'''
