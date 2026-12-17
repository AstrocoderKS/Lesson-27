# 1) Create a parent class named `Person`.

# 2) Inside `Person`, define the constructor `__init__(self, name, idnumber)`:

# a) Store the given `name` in `self.name`.

# b) Store the given `idnumber` in `self.idnumber`.

# 3) Define a method `display(self)` in `Person`:

# a) Print the person's name.

# b) Print the person's id number.

# 4) Create a child class named `Employee` that inherits from `Person`.

# 5) Inside `Employee`, define the constructor

# `__init__(self, name, idnumber, salary, post)`:

# a) Store `salary` in `self.salary`.

# b) Store `post` in `self.post`.

# c) Call the parent class constructor `Person.__init__(self, name, idnumber)`

# to initialize the inherited variables `name` and `idnumber`.

# 6) Create an object `a` of the `Employee` class by passing:

# a) name = 'Rahul'

# b) idnumber = 886012

# c) salary = 200000

# d) post = "Intern"

# 7) Call the method `display()` using the object `a`.

# (This method belongs to the parent class `Person`, but is accessible through inheritance.)

class Country():
    def __init__(self, celebrity, landmark, dish):
        self.celebrity = celebrity
        self.landmark = landmark
        self.dish = dish
    def display(self):
        print(self.celebrity, self.landmark, self.dish)

class Iceland(Country):
    def __init__(self, celebrity, landmark, dish, language, climate, sport):
        self.language = language
        self.climate = climate
        self.sport = sport
        Country.__init__(self, celebrity, landmark, dish)
Obj = Iceland("Bjork", "Hallgrimskirkja", "Kjötsúpa", "Icelandic", "Mild", "Handball")
Obj.display()