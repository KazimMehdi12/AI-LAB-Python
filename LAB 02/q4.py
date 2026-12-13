class Employee:

    def work(self):
        print("Employee is working.")


class Manager(Employee):

    def work(self):
        print("Manager is managing the team.")


class Developer(Employee):

    def work(self):
        print("Developer is writing code.")


class Designer(Employee):

    def work(self):
        print("Designer is creating designs.")


# Creating objects
emp1 = Manager()
emp2 = Developer()
emp3 = Designer()


# Polymorphism
employees = [emp1, emp2, emp3]

for employee in employees:
    employee.work()