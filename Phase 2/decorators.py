#   decorator is a function that takes a function, wraps extra behavior around it, 
#   and returns a new function

# def my_decorator(func):
#     def wrapper():
#         print("Before the function runs")
#         func() # call the original
#         print("After the function runs")
#     return wrapper
# def say_hello():
#     print("Hello!")
# 
# say_hello = my_decorator(say_hello) # wrap it manually
# say_hello()