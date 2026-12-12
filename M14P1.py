#M14P1 Module 14 Patrick Chang 12/12/2026

#define variables
class Employee:
    def __init__(self, first, last, salary):
        self.first = first
        self.last = last
        self.salary = salary
        self.email = first + "." + last + "@company.com"

    def fullname(self):
        return self.first + " " + self.last

    def calc_bonus(self, rate):
        bonus = rate * self.salary
        return bonus


emp1 = Employee("Patrick", "Chang", 78000)

#outputs
print("Name:", emp1.fullname())
print("Email:", emp1.email)
print("Salary: $", format(emp1.salary, ".2f"))

rate = float(input("Enter the bonus rate (as a decimal): "))
bonus = emp1.calc_bonus(rate)

print("Employee Bonus: $", format(bonus, ".2f"))