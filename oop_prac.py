#OOP practice problems

#1. Shopping Cart:-
#       First write it with functions ( add_item(cart, item) , total(cart) passing a list around). Then
#       refactor into a Cart class holding its own items. Feel the difference.

class Cart:
    def __init__(self,item,total):
        self.item = item
        self.total = total

    def add_item(self,item):