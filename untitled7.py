print("Welcome to the Student Data Organizer")
print()

print("select an option")
print("1 Add Student")
print("2 Display all students")
print("3 update student informtion")
print("4 delete the student")
print("5 Display Subject offer")
print("6 Exit ")

var1 = int(input("enter your Choice"))
students = []

while var1 != 6:

 match var1:
    case 1:
     stu_id = (input("enter your stu_id"))
     stu_tup = (stu_id,)
     name = input("enter your name")
     age = int(input("enter your age"))
     grade = input("enter your grade")
     dob = input("enter your dob (YYYY-MM-DD)")
     subject = input("enter your subject")
     sub_set = set(subject.split(","))
     stu_det = {
      "stu_id":stu_tup,

      "name":name,
      "age":age,
      "grade":grade,
      "dob":dob,
      "subject":sub_set
    }
     students.append(stu_det)
     print("Student Added Successfully")

     print()

    case 2:
     print("Display all students")
     for i in students:
       print(i)

    case 3:
     print("Update Student Information")

     upd_id = input("Enter Student ID: ")

     print("1 - Update Age")
     print("2 - Update Subject")

     upd_inp = int(input("Enter your choice: "))

     found = False

     for student in students:
        if student["stu_id"][0] == upd_id:
            found = True

            if upd_inp == 1:
                new_age = int(input("Enter new age: "))
                student["age"] = new_age
                print("Age Updated Successfully")

            elif upd_inp == 2:
                new_subject = input("Enter subjects (comma separated): ")
                student["subject"] = set(new_subject.split(","))
                print("Subjects Updated Successfully")

            break

     if not found:
        print("Student Not Found")
    case 4:
      del_rec = input("Enter Student ID: ")

      for student in students:
          if student["stu_id"][0] == del_rec:
            students.remove(student)
            print("Deleted")
            break
          else:
           print("Not Found")

           print("\nRemaining Students:")
           for student in students:
            print(student)


      print()
    case 6:
      print("Thank you ")
      break
 var1 = int(input("enter your Choice"))

