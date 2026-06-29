




class student:
    def __init__(self):
        self.__marks = 100
        self.name = "kittu"
        
    def get_marks(self):
        return self.__marks
        
s1 = student()

print(s1.name)

print(s1.get_marks())
