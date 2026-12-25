# this is for ITERATIONS, mainly for iterables and iterators:-

# Iterables : jisko Iterate karna hai. 
#       for eg. tuple, set, list

# Iteration: iter(object)

#Iterator : Jo Iterate karta hai.
#       ie. next(object)


nums = [10,12,25,35,59]

it = iter(nums)
while True:
    try:
        x = next(it)
    except StopIteration:
        break
    print(x)


# THIS IS SAME AS :-
#for x in [10,20,30]
#print(x)

# This is simple to understand. We can also create our own Iterators.

# Creating our own Interator:-

# class CountUpTo:
#     def __init__(self, limit):
#         self.limit = limit
#         self.current = 1 # track where we are
#     def __iter__(self):
#         return self # the object is its own iterator
#     def __next__(self):
#         if self.current > self.limit:
#             raise StopIteration # no more items → signal "done"
#             value = self.current
#             self.current += 1 # move forward for next time
#             return value
# for n in CountUpTo:
#     print(n)

#   the for loop calls __iter__ (gets self ), then __next__ again and again — each call returns
#   current and bumps it — until current > limit , when StopIteration ends the loop. Exactly the machinery from #25, now
#    yours.


