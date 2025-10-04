
import csv

student_dict = {}

#add student
def add_student():           
   while True: 
      student_id = input("please input student id : ")
      if student_id in student_dict:
         print("The ID is taken, please input again")
      else:
         break

   student_name = input("please input student name :").lower()
   student_age = input("please input student age :")
   student_major = input("please input student major :")

   student_dict[student_id] = {
      'name':student_name,
      'age':student_age,
      'major':student_major
      }

#update student
def update_student(student_id):
   if student_id in student_dict:
      student_name = input("please enter the student name need to edit, if dont need, please let it blank : ")
      student_age = input("please enter the student age need to edit, if dont need, please let it blank : ")
      student_major = input("please enter the student major need to edit, if dont need, please let it blank : ")

      if student_name != '':
         student_dict[student_id]['name'] = student_name
      if student_age != '':
         student_dict[student_id]['age'] = student_age
      if student_major!= '':
         student_dict[student_id]['major'] = student_major
   else:
      print("not found student")

#remove student
def remove_student(student_id):
   if student_id in student_dict:
      student_dict.pop(student_id)
   else:
      print("Cannot found the ID !!")

#find student:
def find_student(student_name):
   found = False
   for student_id, infor in student_dict.items():
      if infor.get("name") == student_name:
         print(f"student infor : {student_dict[student_id]}")
         found = True
         break
   if not found:
      print("Name is not found, please enter again: ")

#print student list
def display_student():
   print(student_dict)

#generate CSV:
def export_to_csv(student_dict, filename='students.csv'):
    # Open the file in write mode
    with open(filename, mode='w', newline='') as file:
        writer = csv.writer(file)
        
        # Write the header
        writer.writerow(['ID', 'Name', 'Age', 'Major'])
        
        # Write student data
        for student_id, details in student_dict.items():
            writer.writerow([student_id, details['name'], details['age'], details['major']])

#read CSV file:
def read_csv_file():
   with open("students.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)

while True:
   print('*'*50)
   function_choose = int(input(
    "Please choose the function you want to use:\n"
    "1 - add new student\n"
    "2 - Update student\n"
    "3 - Remove student\n"
    "4 - Find student\n"
    "5 - Veiw the student list\n"
    "6 - Print the student list\n"
    "7 - Read the student list\n"
    "8 - Exit\n"
    "Enter your choice: "
    ))
   print('*'*50)

   if function_choose == 1:
      add_student()
   elif function_choose == 2:
      student_id_to_update=input("Please insert the student id need to update : ")
      update_student(student_id_to_update)
   elif function_choose == 3:
      student_id_to_remove=input("Please insert the student ID need to remove : ")
      remove_student(student_id_to_remove)
   elif function_choose == 4:
      student_name_to_find = input("Please insert the student name need to find : ").lower()
      find_student(student_name_to_find)
   elif function_choose == 5:
      display_student()
   elif function_choose == 6:
      export_to_csv(student_dict)
   elif function_choose == 7:
      read_csv_file()
   elif function_choose == 8:
      break
