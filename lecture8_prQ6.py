class student:
    college_name = "milind college of science"

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        print("adding new student in database..")

s1 = student("krushna", 97)
print(s1.name, s1.marks)

print(s1.college_name)
