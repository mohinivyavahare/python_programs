class student:

    def __init__(self, fullname):
        self.name = fullname
        print("adding new student in database..")

s1 = student("karan")
print(s1.name)

s2 = student("krushna")
print(s2.name)