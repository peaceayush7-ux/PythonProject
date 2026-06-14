from student import Student
from calculator import Calculator
from calc import add_calc

s1 = Student("Amit", 22)
s1.display()

calc = Calculator()

print(calc.add(5, 3))
print(calc.multiply(4, 6))
print(calc.divide(10, 2))