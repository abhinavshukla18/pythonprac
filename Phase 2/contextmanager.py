#   context manager is any object with two special methods: __enter__ and __exit__

#   Steps that it follows:- 
#   1. Evaluates the object after with 
#   2. Calls its __enter__() method 
#   3. Stores what __enter__ returned in the as variables
#   4. Runs the indented block 
#   5. Calls __exit__() — ALWAYSS

#   example: Timer:--

# import time
# 
# class Timer:
#     def __enter__(self):
#         self.start = time.time() # note the start time
#         return self # this becomes the value after "as"
# 
#     def __exit__(self, exc_type, exc_value, traceback):
#         end = time.time()
#         print(f"Took {end - self.start:.2f}s")
#         return False # False = don't hide any error
# 
# with Timer() as t:
#     total = sum(range(10_000_000))
# print("Total:", total)
