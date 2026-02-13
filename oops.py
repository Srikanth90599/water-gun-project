# class Student:
#     def __init__(self,name,age,marks):
#         self.name = name
#         self.age = age
#         self.marks = marks
    
# s1 =Student("srikanth",21,98)
# print(s1.name,s1.age,s1.marks)


# class Bankaccount():
#     def __init__(self,name,balance):
#         self.name = name
#         self.amount = balance
#     def deposit(self,amount):
#         self.amount += amount

        

# class Person():
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age   ##basic constructor and method....
#     def display(self):
#         print(self.name,self.age)
# p1 = Person("srikanth",21)
# p1.display()



# class Student():
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks 
#     def pass_or_fail(self):
#         if self.marks>=35:
#             return self.name+" pass "
#         else:
#             return self.name+" fail "
# s1 = [
#     Student("srikanth",100),
#     Student("sri",37),
#     Student("ramesh",23),  ##pass or fail for 3 students
#     Student("suresh",35)
#     ]
# for i in s1:
#    print(i.pass_or_fail())



# class Bank_acc():
#     def __init__(self,name,balance):
#         self.name = name
#         self.balance = balance
#         print("available balance",self.balance)
#     def deposit(self,amount):
#         self.balance+=amount
#         print("deposited amount:",amount)
#     def withdraw(self,amount):
#         self.balance-=amount
#         print("withdraw amount is:",amount)
#     def show_balance(self):
#         return self.balance
# p1 = Bank_acc("srikanth",10000)  ##bank account....
# p1.deposit(5000)
# p1.withdraw(5000)
# print("total balance",p1.show_balance())


# class Rectangle():
#     def __init__(self,l,b):
#         self.length = l
#         self.breath = b    ## area of rectangle....
#     def area(self):
#         return self.length*self.breath
# r1 = Rectangle(2,4)
# print(r1.area())



##INHERITANCE......


# class Person():
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#     def display(self):
#         print("name:",self.name)
#         print("age:",self.age)
# class Student(Person):
#     def __init__(self,name,age,marks):
#         super().__init__(name,age)
#         self.marks = marks
#     def result(self):
#         if self.marks>=35:
#             print(self.name," pass")
#         else:
#             print(self.name," fail")
# s1 = Student("srikanth",21,34)
# s1.display()
# s1.result()
        


# class Employee():
#     def __init__(self,name,salary):
#         self.name = name 
#         self.salary = salary  
#     def details(self):
#         print("name",self.name)
#         print("salary",self.salary)
# class Developer(Employee):
#     def __init__(self,name,salary,language):
#         super().__init__(name,salary)
#         self.language = language
#     def show_language(self):
#         print("language",self.language)
# e1 = Developer("srikanth",50000,"python")
# e1.details()
# e1.show_language()


##METHOD OVER RIDING....

# class Animal():
#     def sound(self):
#         print("make noise")
# class Dog(Animal):
#     def sound(self):
#         print("dog barks")
# d1 = Animal()
# d1.sound()


##multi level inheritance...



# class Person:
#     def show(self):
#         print("I am a person")
# class Student(Person):
#     def study(self):
#         print("I am studying")
# class CollegeStudent(Student):
#     def college(self):
#         print("I am a college student")
# s1 = CollegeStudent()
# s1.show()
# s1.college()
# s1.study()


