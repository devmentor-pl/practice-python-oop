class Employee:
    def __init__(self, name, position):
        self.name = name
        self.position = position
        
    def describe(self):
        return f"{self.name} pracuje na stanowisku {self.position}."

class Teacher(Employee):
    def __init__(self, name, position, subject):
        super().__init__(name, position)
        self.subject = subject

    def describe(self):
        return f"{self.name} jest {self.position} i uczy {self.subject}." 
        
class Doctor(Employee):
    def __init__(self, name, position, specialisation):
        super().__init__(name, position)
        self.specialisation = specialisation

    def describe(self):
        return f"{self.name} to {self.position} {self.specialisation}." 

class Engineer(Employee):
    def __init__(self, name, position, university):
        super().__init__(name, position)
        self.university = university
    
    def describe(self):
        return f"{self.name} jest {self.position} i ukończył {self.university}." 


employee_1 = Employee("Jan Kowalski", "Menedżer")
teacher_1 = Teacher("Anna Nowak", "nauczycielem", "matematyki")
doctor_1 = Doctor("Piotr Nowak", "lekarz", "laryngolog")
engineer_1 = Engineer("Tomasz", "inżynierem", "Politechnikę Rzeszowską")

print(employee_1.describe())
print(teacher_1.describe())
print(doctor_1.describe())
print(engineer_1.describe())