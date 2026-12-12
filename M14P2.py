#M14P2 Module 14 Patrick Chang 12/12/2026

#define variables
class Student:
    def __init__(self, first_name, last_name, district_code, enrolled_credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code
        self.enrolled_credits = enrolled_credits

    def compute_tuition(self):
        if self.district_code.upper() == "I":
            tuition = self.enrolled_credits * 250.00
        else:
            tuition = self.enrolled_credits * 500.00
        return tuition


#students in the class
student1 = Student("Bob", "Grimes", "I", 12)
student2 = Student("Mark", "Smith", "O", 15)

#output results for Student 1 (In-District)
print("Student:", student1.first_name, student1.last_name)
print("District Code:", student1.district_code)
print("Credits:", student1.enrolled_credits)
print("Tuition Owed: $", format(student1.compute_tuition(), ",.2f"))

print()

#output results for Student 2 (Out-of-District)
print("Student:", student2.first_name, student2.last_name)
print("District Code:", student2.district_code)
print("Credits:", student2.enrolled_credits)
print("Tuition Owed: $", format(student2.compute_tuition(), ",.2f"))