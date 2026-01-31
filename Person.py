class Person:
    def __init__(self,name,idnumber):
        self.name=name
        self.idnumber=idnumber

    def display(self):
        print("name", self.name)
        print("id number", self.idnumber)

class Employee(Person):
    def __init__(self,name,idnumber,salary,post):
        self.salary=salary
        self.post=post

        Person.__init__(self,name,idnumber)

obj=Employee("hashir",102,20000,"engineer")
obj.display()