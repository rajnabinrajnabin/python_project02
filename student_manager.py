import json
import os


students = {
 
}

def check_data():
  path = "student.json"
  if(os.path.exists(path)):
     with open(path , 'r') as f:
       data = json.load(f)
       students.update(data)
     
  else:
    with open(path , 'w') as f:
      check_data()
      pass
    
# check_data()
def save_info():
  check_data()
  with open('student.json','a+') as f:
   str_data = json.dumps(students)
   f.write(str_data) 
   
   

   
while True:
  
  print("\n ----WEllCome TO Student Manager App ----")
  print("\n1:You want add student!")
  print("2:You want view student!")
  print("3:You want check student marks fail or pass!")
  print("4:You want exit !")

  check = int(input("\nEnter your number choice !"))

  if(check ==1):
    name = input("\nEnter your student name : ").strip()
    marks = int(input("Enter student maeks : "))
    students[name] = marks
    save_info()
  elif(check == 2):
    check_data()
    if students:
     for name , marks in students.items():
       print(f"{name} : {marks}")
    else:
      print("Student not found !")
  elif(check ==3):
    check_data()
    if students:
      name = input("Enter your student name : ")
      if(name in students):
       marks = students[name]
       if(marks >=40):
        print(f"{name} is Pass.")
       else:
         print(f"{name} is Fail.")
    else:
      print("Student not found !")
  elif(check == 4):
    print("You successfully exit form student manager app !")
    break
    
  else:
    print("You entered invalid input !!")
    
  

  
