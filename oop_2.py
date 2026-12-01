from copy import deepcopy


class Book:
    def __init__(self, title):
        self.title = title


inventory = {"B101": Book("Python Basics")} #this makes the original book
shallow = inventory.copy() #this gives the same book
deep = deepcopy(inventory) # this makes a spearate copy of that book

shallow["B101"].title = "Python Practice"
shallow["B102"] = Book("SQL Basics")

print(inventory["B101"].title)
print("B102" in inventory)
print(deep["B101"].title)