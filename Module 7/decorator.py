import math
import time

def timer (func):
    def inner(*args, **kwargs):
        print ("Time started")

        start = time.perf_counter()
        result = func (*args, **kwargs)
        end = time.perf_counter()

        print ("Time ended")
        print(f"Total time taken: {end-start:.6f} seconds")
        return result
    return inner

@timer
def get_factorial (n):
    print ("Factorial starting")
    result = math.factorial(n)
    print(f"Factorial of {n} is : {result}")
    return result
get_factorial (n = 100)