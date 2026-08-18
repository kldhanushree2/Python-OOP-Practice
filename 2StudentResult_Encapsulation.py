'''Student Result System — Encapsulation
Concept: Encapsulation and Class Design
Create a Student class containing name, roll number and marks for five subjects.
Requirements:
• Marks must be between 0 and 100.
• Calculate total, average and grade.
• Marks must not be directly modified from outside the class.
• Create at least three students and display their results.'''
class Student:
    def __init__(self,name,roolno,marks):
        self.name=name
        self.rollno=roolno
        self.__mark=[]
        for i in marks:
            if i>=0 and i<=100:
                self.__mark.append(i)
            else:
                print("Invalid mark")
                self.__mark.append(0)
    def get_marks(self):
        return self.__mark
    
    def set_marks(self,mark):
        self.__mark = []
        for i in mark:
            if i>=0 and i<=100:
                self.__mark.append(i)
            else:
                print("Invalid mark")
                self.__mark.append(0)

    def total(self):
        return sum(self.__mark)

    def average(self):
        return self.total() / 5

    def grade(self):
        avg = self.average()

        if avg >= 90:
            return "A"
        elif avg >= 80:
            return "B"
        elif avg >= 70:
            return "C"
        elif avg >= 60:
            return "D"
        elif avg >= 50:
            return "E"
        else:
            return "Fail"

    def display(self):
        print("Name:", self.name)
        print("Roll No:", self.rollno)
        print("Marks:", self.get_marks())
        print("Total:", self.total())
        print("Average:", self.average())
        print("Grade:", self.grade())


s = Student("Dhanu", 51, [80, 90, 92, 43, 64])

s.display()