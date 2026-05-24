class Student:
    def __init__(self, name, surname, age):
        self.name = name
        self.surname = surname
        self.age = age

    def get_info(self):
        print(self.name, self.surname)


class School:
    def __init__(self, school_name, address):
        self.school_name = school_name
        self.address = address
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def remove_student(self, index):
        del self.students[index]

    def show_students(self):
        for student in self.students:
            student.get_info()


school = School("N161 School", "Tbilisi")

student1 = Student("erekle", "machavariani", 15)
student2 = Student("mariam", "tsintsadze", 16)
student3 = Student("data", "razmadze", 14)

school.add_student(student1)
school.add_student(student2)
school.add_student(student3)

school.show_students()

print("------")

school.remove_student(1)

school.show_students()