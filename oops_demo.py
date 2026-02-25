# oops_demo.py

class Employee:

    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def display(self):
        print(self.emp_id, self.name, self.__salary)


class Manager(Employee):

    def display(self):
        print("Manager:", self.emp_id, self.name, self.get_salary())


emp1 = Employee(101, "Subasri", 50000)
emp1.display()

mgr1 = Manager(201, "Rahul", 80000)
mgr1.display()