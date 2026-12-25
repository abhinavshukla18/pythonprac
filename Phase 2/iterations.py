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

