# this is for ITERATIONS, mainly for iterables and iterators:-

nums = [10,12,25,35,59]

it = iter(nums)
while True:
    try:
        x = next(it)
    except StopIteration:
        break
    print(x)