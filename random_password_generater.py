import random
import string

file_name = 'passwords.txt'
passwords ={}

def load_data():
  try:
     with open('passwords.txt' ,'r') as f:
       
       lines = f.readlines()
       for line in lines:
        site , password = line.strip().split(":")
        passwords[site] = password
        
  
  except:
     pass
   
load_data()

def upload_data():
  
  with open('passwords.txt', 'w') as f:
    for site ,  password in passwords.items():
      f.write(f"{site}:{password}\n")
  
def update_data():
  with open(file_name , 'r+') as f:
    data = f.readlines()
    for pas in data:
      print(pas)
     
    site = input("Enter your site you want to update : ")
    if(site in passwords.keys()):
      passwords[site] = input("Enter your password here : ").strip()
      upload_data()
      print("Site was successfully updated !")
    else:
      print("Site not found !")
      pass
    
  

def savePassowrd():
  site = input("Enter site: ")
  password = input("Enter password: ")
  
  with open('passwords.txt' , 'a') as f:
    f.write(f"{site}:{password}\n")
    print("Password saved successfully...")
  

def viewPassword():
   load_data()
   if not passwords :
    print("No password founds")
   else:
    
    for site , pwb in passwords.items():
     print(f"{site} : {pwb}")
     
def delete_data():
 if(passwords.items()):
  new_data ={}
  viewPassword()
  site = input("Above  the site , chose you want delete site .!").strip()
  load_data()
  if(site not in passwords.keys()):
    print("not present" , site)
  else:
    print("yes present", site)
    for site_name , password in passwords.items():
     
      if(site == site_name):
        pass
      else:
      
        new_data[site_name] = password
    passwords.clear()
    passwords.update(new_data)
   
    upload_data()
    print(f"Your site {site} is deleted for the database succussfully !")
    viewPassword()
 else:
   print("No data in DataBase !!!")
   pass
def generatePass():
  char = string.ascii_letters + string.digits + "!@#$%^&*()_-+=<>/?|`~"
  password = "".join(random.choice(char) for _ in range(16))
  print("Your password generated is : " , password)

while True:
 print("\n ----Welcome To Password saver and Generater Program ----\n")
 print("1: For Save Password")
 print("2: For view Password")
 print("3: For Generate Password")
 print("4: For DELETE Password")
 print("5: For UPDATE Password")
 print("6: exit..\n")
 
 choice = input("Enter your choice here : ")
 
 if(choice =='1'):
   savePassowrd()
 elif(choice =='2'):
   viewPassword()
 elif(choice =='3'):
   generatePass()
 elif(choice =='4'):
   delete_data()
 elif(choice =='5'):
   update_data()
 elif(choice =='6'):
  print("GOOD BYE !")
  pass
 else:
   print(f"invalid input {choice}")

