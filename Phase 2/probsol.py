#Friends eat out. Given the bill amount, tip percentgae, and how many people, tell each person's split

def add_tip(bill,percent):
    tip = bill*(percent/100)
    return tip

def split(total,people):
    each = total/people
    return each

people = int(input("Enter no. of friends: "))
bill = float(input("Enter bill amount: "))
percent = float(input("Enter tip percentage: "))

print(f"Tip is {add_tip(bill,percent)}")

total = add_tip(bill,percent) + bill

print(f"Amount per person is {split(total,people)}")

# commit farming