class student:
    college_name = "milind college of science"

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def welcome(self):
        print("welcome student,", self.name)

    def get_marks(self):
        return self.marks

s1 = student("krushna", 98)
s1.welcome()
print(s1.get_marks())
