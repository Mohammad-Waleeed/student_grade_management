studentsgrades  = {}

def addstudent(name,grade):
    studentsgrades [name] = grade
    
    print(f"{studentsgrades} has beed added with grade = {grade} ")

def deletestudent(name):
    if name  in studentsgrades:
        del studentsgrades[name]
        print (f"student {studentsgrades} has been deleted")
    else:
        print("student not found")

def updatestudent(name,grade):
    if name in studentsgrades:
        studentsgrades [name] = grade
        print(f"student {name} grades {grade} has been updated ")
    else:
        print("student not found")    

def viewallstudents():
     if studentsgrades :
        for name, grade in studentsgrades.items():
            print(f"{name}:{grade}")

     else:
         print("no student found")

def main():
    while True:
        print("welcome to student management app")
        print('1: add student')
        print('2: delete student')
        print('3: update student')
        print('4: viewall students')
        print('5: exit')

        number  = int(input("enter your number"))
        if  number == 1:
            name =  input("enter the name to add the student")
            grade = int(input("enter student grade = "))
            print(f"your student {name} : {grade} has been added ")
            addstudent("subhan",99)
        elif number == 2:
            input("enter the name  to delete the student ")       
            deletestudent("waleed")
            print("your student name has been deleted suuccessfully")
        elif number ==3:
            name = input("enter the name to update")
            grade = input("enter the new grade")
            print(f"{name} updated with marks {grade} ")
            updatestudent("ali",200)
        elif number == 4 :
            viewallstudents()
        elif number == 5 :
            print("the app is closing")
            break    

        else:
            print("invalid number")    

main()

# studentgrades = { }


# def addstudent(name,grade):

#     studentgrades[name] = grade
#     print(f"added {name} with a {grade} ")


# def updatestudent(name,grade):
#     if name in studentgrades:
#         studentgrades[name] = grade
#         print(f"updated {name} with a {grade}")
#     else:
#         print(f"{name} not found ")    

# def deletestudent(name):
#     if name in studentgrades:
#         del studentgrades[name]
#         print(f"{name} has been deleted")
#     else:
#         print(f"{name} is not found")    

# def displayallstudents():
#     if studentgrades:
#         for name , grade in studentgrades():
#             print(f"{name}:{grade}")
#     else:
#         print("no student found")        

# def main():
#     while True:
#         print("welcome to management app")
#         print("1: add student")
#         print("2: update student")
#         print("3: delete student")
#         print("4: view student")
#         print("5: exit")

#         choice = int(input("enter your choice"))
#         if choice == 1:
#             name = input("enter student name")
#             grade  = input("enter grade")
#             addstudent("naqi",111)

#         elif choice == 2:
#             name = input("enter student name")
#             grade = int(input("enter grade"))
#             updatestudent("waleed",56)

#         elif choice == 3:
#             name = input("enter name to delete")
#             del studentgrades[name]
#         elif choice == 4:
#             displayallstudents()

#         elif choice == 5:
#             print("closing program.....")
#             break
#         else:
#             print("invalid choice")
# main()                








