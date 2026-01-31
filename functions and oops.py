def welcome():
    print("welocome to sathyabama")
welcome()
#9 types of functions
#1 no return type without argument function in python
def add():
    a = int(input("enter the value of a : ")
    b = int(input("enter the value of b : ")
    c = a+b
    print("total ",c)
add()
 def sub(a,b):
     c = a - b
     print("Difference : ",c)
 sub(25,2)
#2 return type without arguement function in python
  def mul():
      a = int(input("enter the value of a : ")
      b = int(input("enter the value of b : ")
      c = a*b
      return c
    x=mul()
    print("mul ",x)
#3 return type with argument function in python
    def div(a,b):
         c = a / b
         return c
    x = div(25,2)
    print("div",x)
#4 arbitary arguments function in python
   def class_9(*students):
       print(students)
    for user in students:
        print(user)
#5 keyword arguements function in python
        def message(name,age):
            print(name,"age is",age)
        message(age=24, name="ram")
#6arbitrary keyword arguements in python
        def biodata(**data)
           print(data)
        biodata(name = "darsan",age=25, gender="male")
#7 default parameter function in python
        def user(name, city="salem"):
            print(name, "is from ",city)
        user("ram", "namakkal")
        user("sam")
#8 passing a list as an arguement in function python
        def total(marks):
            return sum(marks)
        print("Total : ",total([55,75,80,95,47]))
#factorial
         def factorial(x):
             pass
        factorial(5)

       def factorial(x):
           if x==1:
               return 1
            else:
                return (x * factorial(x-1))
        print("factorial : ",factorial(5))
#9 lambda functions
        c=lambda a:a +50
        print(c(5))
#date time in python
           import datetime as dt
           current_date=date.today()
           print("
#math function
           import math
           print(math.sqrt(4))
           print(math.ceil(1.55))
           print(math.floor(1.555))
           print(math.factorial(5))
           print(math.fabs(-5))
           print(math.pow(2,3))
           print(math.log2(2))
           print(math.pi)
           print(math.e)
#try block in python
             try:
                 a = 10/0
                 except exception as e:
                    print(e)
                  else:
                      print("A value : ",a)
                 finally:
                     print("THANK YOU")




OOPS
#CLASSES AND OBJECTS
class demo():
    pass
a = 10
print(type(demo))
#checking of instance
class car():
    pass
swift=car()
print(isinstance(swift,car))
print(isinstance(a,int))
print(type(swift))

class student()
    name = "ram kumar"
    age = 25
#getattr method
    print(getattr(Student, 'name'))
    print(getattr(student,'age'))
#dotnotation
    print(student.name)
    print(student.age)
#setattr
    setattr(student,'name',darsan)
    print(student.name)
#delattr
    print(student.__dict__)
    delattr(student,city)
    print(student.city)
#instanceattribute
    class user:
        course = 'java'
        o = user()
        print(user.__dict__)
        print(user.course)
        print(o.__dict__)
        o.course="python"
        print=(o.course)

        o2=user()
        print(o2.course)
#class methods
        class student:
            name="darsan"
            age=25

            def print():
                print("name : ",Student.name)
                print("age : ",student.age)
            student.print()
            print(student.__dict__)

            print(getattr(student,"printall"))
            getattr(student,"printall")()
            print(student.__dict__['printall']()
#instancemethods
       class student:
           name="Darsan"
           age=25

           def printall(self):
               print("name : ",Student.name)
               
                

                  
        
        

