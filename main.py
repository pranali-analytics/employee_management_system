
# =================================
#     EMPLOYEE MANAGEMENT SYSTEM
# =================================
# Language : Python
# Topic    : OOP
# =================================

# Person Class

class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


# Employee Base Class

class Employee:

    def __init__(self, employee_id, name, age, salary):
        self.__employee_id = employee_id
        self.name = name
        self.age = age
        self.__salary = salary

    # Getter Methods

    def get_employee_id(self):
        return self.__employee_id

    def get_salary(self):
        return self.__salary

    # Setter Methods

    def set_employee_id(self, employee_id):
        self.__employee_id = employee_id

    def set_salary(self, salary):
        self.__salary = salary

    # Display Employee Details

    def display(self):
        print("Employee ID:", self.__employee_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Salary:", self.__salary)

    # Destructor

    def __del__(self):
        print("Employee Object Destroyed")


# Manager Derived Class

class Manager(Employee):

    def __init__(self, employee_id, name, age, salary, department):
        super().__init__(employee_id, name, age, salary)
        self.department = department

    # Method Overriding

    def display(self):
        super().display()
        print("Department:", self.department)


# Developer Derived Class

class Developer(Employee):

    def __init__(self, employee_id, name, age, salary, language):
        super().__init__(employee_id, name, age, salary)
        self.language = language

    # Method Overriding

    def display(self):
        super().display()
        print("Programming Language:", self.language)


# Creating Person Object

person1 = Person("Pranali", 20)

print("\n--- Person Details ---")
person1.display()


# Creating Objects

emp1 = Employee(101, "Pranali", 20, 30000)
mgr1 = Manager(102, "Tanisha", 20, 50000, "HR")
dev1 = Developer(103, "Shruti", 28, 40000, "Python")


# Display Employee Details

print("\n--- Employee Details ---")
emp1.display()

print("\n--- Manager Details ---")
mgr1.display()

print("\n--- Developer Details ---")
dev1.display()


# Checking Inheritance

print("\n--- Inheritance Checking ---")

print("Manager is subclass of Employee:", issubclass(Manager, Employee))
print("Developer is subclass of Employee:", issubclass(Developer, Employee))


# Getter and Setter Testing

print("\n--- Getter and Setter Testing ---")

print("Employee ID:", emp1.get_employee_id())
print("Original Salary:", emp1.get_salary())

emp1.set_employee_id(201)
emp1.set_salary(35000)

print("Updated Employee ID:", emp1.get_employee_id())
print("Updated Salary:", emp1.get_salary())


# Main Menu

while True:

    print("\n===== EMPLOYEE MANAGEMENT SYSTEM =====")
    print("1. Create a Person")
    print("2. Create an Employee")
    print("3. Create a Manager")
    print("4. Show Details")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter Person Name: ")
        age = int(input("Enter Person Age: "))
        person1 = Person(name, age)
        print(f"Person created with name: {name} and age: {age}.")

    elif choice == "2":
        employee_id = input("Enter Employee ID: ")
        name = input("Enter Employee Name: ")
        age = int(input("Enter Employee Age: "))
        salary = int(input("Enter Employee Salary: "))
        emp1 = Employee(employee_id, name, age, salary)
        print(f"Employee created with ID: {employee_id}.")

    elif choice == "3":
        employee_id = input("Enter Employee ID: ")
        name = input("Enter Manager Name: ")
        age = int(input("Enter Manager Age: "))
        salary = int(input("Enter Manager Salary: "))
        department = input("Enter Department: ")

        mgr1 = Manager(employee_id, name, age, salary, department)
        print(f"Manager created with ID: {employee_id}.")

    elif choice == "4":

        print("\nChoose details to show:")
        print("1. Person")
        print("2. Employee")
        print("3. Manager")

        detail_choice = input("Enter your choice: ")

        if detail_choice == "1":
            print("\nPerson Details:")
            person1.display()

        elif detail_choice == "2":
            print("\nEmployee Details:")
            print("Name:", emp1.name)
            print("Age:", emp1.age)
            print("Employee ID:", emp1.get_employee_id())
            print("Salary:", emp1.get_salary())

        elif detail_choice == "3":
            print("\nManager Details:")
            print("Name:", mgr1.name)
            print("Age:", mgr1.age)
            print("Employee ID:", mgr1.get_employee_id())
            print("Salary:", mgr1.get_salary())
            print("Department:", mgr1.department)

    elif choice == "5":
        print("Exiting the system...")
        print("Goodbye!")
        break

    else:
        print("Invalid Choice!")
