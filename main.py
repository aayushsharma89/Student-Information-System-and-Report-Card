from os import *
import sys
from colorama import *
from pwinput import *
import mysql.connector as cc
import time
from tqdm import *

def change_password():
   system('color 0f')
   system('cls')
   print(Fore.RED+Back.BLACK+Style.BRIGHT+' '*50+"CHANGE PASSWORD")
   print(Fore.RED+Back.BLACK+Style.BRIGHT+' '*50+"---------------")
   print()
   print(Fore.BLUE+Back.BLACK+Style.BRIGHT)
   current=input(' '*45+"ENTER THE CURRENT PASSWORD:")
   con=cc.connect(host="localhost",user="root",password="2705",database="college",autocommit=True)
   cur=con.cursor()
   q="select * from admin where password=%s"
   val=(current,)
   cur.execute(q,val)
   row=cur.fetchone()
   if row==None:
      print(' '*35+"INCORRECT PASSWORD")
   else:
      print()
      newpass=input(' '*45+"ENTER THE NEW PASSWORD:")
      q="update admin set password"
      val=(newpass,)
      cur.execute(q,val)
      print(' '*45+"SUCCESSFULLY UPDATED")
   system('pause')
      
   
def display_marksheet():
   system('color 3f')
   system('cls')
   print('\n'*10)
   n=int(input(" "*45+"Enter the RNO:"))
   con=cc.connect(host="localhost",user="root",password="2705",database="college",autocommit=True)
   q="select*from student2,marks where student2.RNO=marks.RNO and marks.RNO=%s"
   val=(n,)
   cur=con.cursor()
   cur.execute(q,val)
   row=cur.fetchone()
   if row==None:
      print('\n'*1)
      print(" "*45+"Not Found")
      system('pause')
   else:
      system('color 0f')
      system('cls')
      print(' '*45+Back.BLACK+Fore.WHITE+Style.BRIGHT+"BHARAT INSTITUTE OF TECHNOLOGY")
      print(' '*45+Back.BLACK+Fore.WHITE+Style.BRIGHT+"---------------------------------")
      print(' '*45+Back.BLACK+Fore.RED+Style.BRIGHT+"    PARTAPUT BYPASS, MEERUT")
      print(' '*45+Back.BLACK+Fore.WHITE+Style.BRIGHT+"   ----------------------------")
      print()
      print(' '*45+Back.BLACK+Fore.BLUE+Style.BRIGHT+"       M A R K S H E E T")
      print(' '*45+Back.BLACK+Fore.WHITE+Style.BRIGHT+"       -----------------")
      print(' '*10+Back.BLACK+Fore.BLUE+Style.BRIGHT+"ROLL NUMBER     :",row[0],' '*45,"COURSE/CLASS :",row[7])
      print(' '*10+Back.BLACK+Fore.GREEN+Style.BRIGHT+"STUDENT'S NAME :",row[1],' '*43,"SECTION      :",row[8])
      print(' '*9+Back.BLACK+Fore.RED+Style.BRIGHT+" FATHER'S NAME    :",row[2],' '*36,"DATE OF BIRTH:",row[4])
      print(Back.BLACK+Fore.WHITE+Style.BRIGHT+'-'*120)
      print(Fore.YELLOW+"%10s %20s %20s %20s %20s"%("SNO","SUBJECT","MAX. MARKS","MARKS. OBTAIN","GRADE")) 
      print(Back.BLACK+Fore.WHITE+Style.BRIGHT+'-'*120)
      if row[15]>=80:
         g='A'
      elif row[15]>=60:
         g='B'
      elif row[15]>=40:
         g='C'
      else:
         'F'
      print(Fore.GREEN+"%10s %20s %20s %20s %20s"%(1,row[10],100,row[15],g))
      if row[16]>=80:
         g='A'
      elif row[16]>=60:
         g='B'
      elif row[16]>=40:
         g='C'
      else:
         'F'
      print(Fore.BLUE+"%10s %20s %20s %20s %20s"%(2,row[11],100,row[16],g))
      if row[17]>=80:
         g='A'
      elif row[17]>=60:
         g='B'
      elif row[17]>=40:
         g='C'
      else:
         'F'
      print(Fore.RED+"%10s %20s %20s %20s %20s"%(3,row[12],100,row[17],g))
      if row[18]>=80:
         g='A'
      elif row[18]>=60:
         g='B'
      elif row[18]>=40:
         g='C'
      else:
         'F'
      print(Fore.GREEN+"%10s %20s %20s %20s %20s"%(4,row[13],100,row[18],g))
      if row[19]>=80:
         g='A'
      elif row[19]>=60:
         g='B'
      elif row[19]>=40:
         g='C'
      else:
         'F'
      print(Fore.BLUE+"%10s %20s %20s %20s %20s"%(5,row[14],100,row[19],g))
      print(Back.BLACK+Fore.WHITE+Style.BRIGHT+'-'*120)
      print(Fore.BLUE+' '*45+"TOTAL MARKS   :",row[20])
      print(Fore.BLUE+' '*45+"PERCENTAGE    :",row[21])
      print(Fore.BLUE+' '*45+"GRADE         :",row[22])
      system('pause')   

while True:
   system("color 5f")
   system('cls')
   print("\n"*8)
   uname=input(Fore.YELLOW+Style.BRIGHT+" "*40+"Enter the User name:")
   print()
   pa=pwinput(prompt=" "*40+"Enter password:",mask="*")
   con=cc.connect(host="localhost",user="root",password="2705",database="college")
   cur=con.cursor()
   q="select * from admin where name=%s and password=%s"
   val=(uname,pa)
   cur.execute(q,val)
   row=cur.fetchone()
   if row==None:
       print()
       print(Fore.WHITE+" "*30+"Incorrect user name or password")
       choice=input(" "*30+"Try again y/n ?")
       if choice in 'yY':
           continue
       else:
           sys.exit()
   else:
       con.close()
       break
system('color 7f')
system('cls')
print('\n'*3)
print(Fore.BLACK+' '*40+"S T U D E N T  I N F O R M A T I O N")
print()
print(Fore.BLACK+' '*40+"                &")
print()
print(Fore.BLACK+' '*40+"R E P O R T  C A R D / M A R K S H E E T")
print()
print(Fore.BLACK+' '*40+"         Version:1.0")
print('/n')
print(Fore.RED+' '*40+"Developed By:AAYUSH SHARMA")
print()
print()
print()
print()
for i in tqdm(range(20),desc="Please Wait"):
   time.sleep(0.3)   
while True:
   system('color 0f')
   system('cls')
   print('\n'*3)
   print(Back.BLACK+Fore.YELLOW+" "*50+"M A I N  M E N U")
   print(Back.BLACK+Fore.YELLOW+" "*46+"-------------------------")
   print(Back.BLACK+Fore.GREEN+" "*49+"1  Student Menu")
   print()
   print(Back.BLACK+Fore.GREEN+" "*49+"2  Marks Entry Menu")
   print()
   print(Back.BLACK+Fore.GREEN+" "*49+"3  Report Card/Marksheet")
   print()
   print(Back.BLACK+Fore.GREEN+" "*49+"4  Change Password")
   print()
   print(Back.BLACK+Fore.GREEN+" "*49+"5  Exit")
   print(Back.BLACK+Fore.GREEN+" "*45+"---------------------------")
   print()
   choice=int(input(Back.BLACK+Fore.WHITE+" "*49+"Enter Your Choice ?"))
   if choice==1:
      import student
      student.student_menu()
   elif choice==2:
      import marks
      marks.marks_entry()
   elif choice==3:
      display_marksheet()
   elif choice==4:
      change_password()
   else:
      sys.exit()
