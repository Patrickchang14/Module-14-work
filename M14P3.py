#M14P3 Module 14 Patrick Chang

#define variables
class Student:
    def __init__(self, first_name, last_name, district_code, enrolled_credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code.upper()
        self.enrolled_credits = enrolled_credits

    def compute_tuition(self):
        tuition_rates = {
            "I": 250.00,
            "O": 500.00,
            "X": 800.00,
            "G": 250.00
        }

        rate = tuition_rates.get(self.district_code, 500.00)
        tuition = self.enrolled_credits * rate
        return tuition


#students and district code
student1 = Student("Patrick", "Chang", "I", 12)
student2 = Student("Mark", "Smith", "O", 15)
student3 = Student("Chris", "Cross", "X", 12)
student4 = Student("Bob", "Grimes", "G", 9)

students = [student1, student2, student3, student4]

for s in students:
    #outputs
    print("Student:", s.first_name, s.last_name)
    print("District Code:", s.district_code)
    print("Credits:", s.enrolled_credits)
    print("Tuition Owed: $", format(s.compute_tuition(), ",.2f"))
    print()