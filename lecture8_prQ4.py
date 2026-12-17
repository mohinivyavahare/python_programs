class student:

    def __init__(self, name, marks):
        self.name = name 
        self.marks = marks
        print("adding new database..")

s1 = student("karan", 90)
print(s1.name, s1.marks)

s2 = student("krushna", 95)
print(s2.name, s2.marks)