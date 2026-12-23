#OOP practice problems

#1. Shopping Cart:-
#       First write it with functions ( add_item(cart, item) , total(cart) passing a list around). Then
#       refactor into a Cart class holding its own items. Feel the difference.

# class Cart:
#     def __init__(self):
#         self.items = []
# 
#     def add_item(self, item):
#         self.items.append(item)
# 
#     def total(self):
#         return sum(self.items)
# 
# # Usage
# my_cart = Cart()
# my_cart.add_item(10)
# my_cart.add_item(25)
# print(my_cart.total())


#2. Player Score:- 
#       Model a game player with a name and score . Methods: add_points(n) , lose_points(n) (never
#       below 0), and show() . Create two players and play a few rounds.

# class Player:
#     def __init__(self, name):
#         self.name = name
#         self.score = 0
# 
#     def add_points(self, n):
#         self.score += n
# 
#     def lose_points(self, n):
#         self.score = max(0, self.score - n)
# 
#     def show(self):
#         print(f"{self.name}: {self.score}")
# 
# 
# # Create two players
# p1 = Player("Alex")
# p2 = Player("Sam")
# 
# # Play a few rounds
# p1.add_points(10)
# p2.add_points(15)
# 
# p1.lose_points(4)
# p2.lose_points(20)  # Drops to 0, never negative
# 
# p1.add_points(5)
# 
# # Show final scores
# p1.show()  # Alex: 11
# p2.show()  # Sam: 0
