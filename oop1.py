
class Employee :

    def __init__(self,fullname, position, status, age ):
        self.fullname =fullname
        self.position=position
        self.status= status
        self.age= age

    def work(self):
        print(self.fullname, "is working")

employee1= Employee("Ken Mwenda ", "managing director", "Married",40)
print(employee1.fullname ,employee1.position, employee1.status, employee1.age)




employee2= Employee("Mark Joe ", "Lecturer", "Married",38)
print(employee2.fullname ,employee2.position, employee2.status, employee2.age)

employee3= Employee("Jean Kamau ", "Program Manager", "Single",34)
print(employee3.fullname ,employee3.position, employee3.status, employee3.age)












































































































