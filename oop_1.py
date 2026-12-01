class User:
    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name


class Student(User):
    def __init__(self, user_id, name):
        super().__init__(user_id, name) # super lets it use method in parent class
        self.borrowed_ids = []
        
class Librarian(User):
      def __init__(self, user_id, name):
          super().__init__(user_id, name)
          self.catalog_actions = []
    


first = Student("S01", "Pulkit")
second = Student("S02", "Asha")
third = Librarian("L01", "Mira")
third.catalog_actions.append("B101")
first.borrowed_ids.append("B101")

print(first.user_id, first.borrowed_ids)
print(second.user_id, second.borrowed_ids)  
print(third.user_id)