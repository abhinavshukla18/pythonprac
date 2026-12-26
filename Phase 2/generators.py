# GENERATORS
#    generator does the exact same job as Iterators, but you write it like a normal 
#    function and use yield instead of return.

# Generator version for "CountUpTo":-

# def count_up_to(limit):
#     current = 1
#     while current <= limit:
#         yield current   
#         current += 1
# 
# for n in count_up_to(3):
# print(n)

# We use "YIELD" instead of "return" in Generators
# Advantages :-

# -> Pauses the function, keeps it alive
# -> Remembers all local variables
# -> Sends back many values, one per call
# -> Resumes right after the last yield