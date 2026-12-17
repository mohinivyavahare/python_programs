class student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    @staticmethod
    def hello():
        print("hello student, welcome to milind college of science")

    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum += val
        print("hi", self.name, "your avg score is:", sum/3)

s1 = student("mohini", [99, 96, 94])
s1.get_avg()

s1.hello()

s1.name = "krushna"
s1.get_avg()

