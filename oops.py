from abc import ABC, abstractmethod

# 🔹 Abstraction
class Employee(ABC):

    def __init__(self, name, salary):
        # 🔹 Encapsulation
        self._name = name
        self._salary = salary

    @abstractmethod
    def get_info(self):
        pass


# 🔹 Inheritance
class Developer(Employee):

    def __init__(self, name, salary, language):
        super().__init__(name, salary)
        self.language = language

    # 🔹 Polymorphism (Method Overriding)
    def get_info(self):
        return f"Developer: {self._name}, Salary: ₹{self._salary}, Language: {self.language}"

    # 🔹 Method Overloading (default arguments)
    def calculate_bonus(self, base, performance=0):
        return base + performance


class Manager(Employee):

    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    # 🔹 Polymorphism (Method Overriding)
    def get_info(self):
        return f"Manager: {self._name}, Salary: ₹{self._salary}, Team Size: {self.team_size}"


# 🔹 Object creation
d1 = Developer("bhargav", 80000, "Python")
m1 = Manager("raju", 120000, 10)

# 🔹 Method calls
print(d1.get_info())
print("Bonus:", d1.calculate_bonus(5000))
print("Bonus with performance:", d1.calculate_bonus(5000, 3000))

print("------------------")

print(m1.get_info())
