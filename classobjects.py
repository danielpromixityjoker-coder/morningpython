#class is a blueprint of an object.
#object is an instance of a class.
class student:
       #Attributes
             name="Daniel"
             age=23
             gender="Male"
             course= "MIT"

             #Behaviour/functions
             def study(self):
                  print("student is studying")


student1 = student() #creating an object
student1.study()
print(student1.name)


student2=student()
student2.study()



student3=student()
print(student3.name)




























