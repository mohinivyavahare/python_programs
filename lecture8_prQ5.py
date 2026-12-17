class student:

    def __init__(self, friends, name, habbits):
        self.friends = friends
        self.name = name
        self.habbits = habbits
        print("adding new friends in database..")

s1 = student(["sakshi", "krushna", "achal", "shruti"], "mohini", ["reading", "traveling"])
print(s1.friends)
print(s1.name)
print(s1.habbits)