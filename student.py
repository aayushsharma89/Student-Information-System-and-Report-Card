from os import *
import sys
from colorama import *
import mysql.connector as cc
def add_student():
    system('color 6f')
    system('cls')
    print(Fore.WHITE+Style.BRIGHT+Back.BLUE+"ADD NEW STUDENT")
    print('-'*50)
    RNO=int(input("Enter the RNO:"))
    NAME=input("Enter the Name:")
    FNAME=input("Enter Father's name:")
    GENDER=input("Enter the Gender M/F:")
    print("Enter Date Of Birth")
    D=input('Day:')
    M=input('Month:')
    Y=input('Year:')
    DOB=Y+'-'+M+'-'+D
    ADDRESS=input('Enter the Address:')
    PHONENO=int(input("Enter Phone No:"))
    COURSE=input("Enter the Course:")
    SECTION=input("Enter the Section:")
    con=cc.connect(host="localhost",user="root",password="2705",database="college",autocommit=True)
    cur=con.cursor()
    q="insert into student2 values(%s,%s,%s,%s,%s,%s,%s,%s,%s)";
    val=(RNO,NAME,FNAME,GENDER,DOB,ADDRESS,PHONENO,COURSE,SECTION)
    cur.execute(q,val)
    con.close()
    print("Successfully Saved")
    system('pause')
def delete_student():
    system('color 3f')
    system('cls')
    print(Fore.YELLOW+Style.BRIGHT+"DELETE STUDENT RECORD")
    print(Fore.YELLOW+Style.BRIGHT+"-"*40)
    n=int(input("Enter RNO:"))
    con=cc.connect(host='localhost',user='root',password='2705',db='college',autocommit='True')
    cur=con.cursor()
    q="select*from student2 where RNO=%s"
    val=(n,)
    cur.execute(q,val)
    row=cur.fetchone()
    if row==None:
        print(Fore.PINK+Style.BRIGHT+"Not found")
    else:
        print("Record found\n")
        print("-"*30)
        print("RNO    :",row[0])
        print("NAME   :",row[1])
        print("FNAME  :",row[2])
        print("GENDER :",row[3])
        print("DOB    :",row[4])
        print("ADDRESS:",row[5])
        print("PHONE  :",row[6])
        print("COURSE:",row[7])
        print("SECTION:",row[8])
        print("-"*40)
        ch=input("Delete it Y/N ?")
        if ch in 'yY':
            q="delete from student2 where RNO=%s"
            cur.execute(q,val)
            print()
            print('Successfully Deleted')
            system('pause')
def list_student():
    system('color 2f')
    system('cls')
    print(Fore.WHITE+Style.BRIGHT+Back.GREEN+" "*50+"LIST OF STUDENTS")
    print('-'*120)
    print(Fore.WHITE+"%5s %10s %10s %10s %12s %15s %10s %10s %10s"%("RNO",'NAME','FNAME','GENDER','DOB','ADDRESS','PHONE','COURSE','SECTION'))
    print('-'*120)
    con=cc.connect(host='localhost',user='root',password='2705',db='college',autocommit='True')
    cur=con.cursor()
    q="select*from student2"
    cur.execute(q)
    for row in cur:
        print(Fore.WHITE+"%5s %10s %10s %8s %16s %10s %10s %10s %10s"%(row[0],row[1],row[2],row[3],row[4],row[5],row[6],row[7],row[8]))
    system('pause')
def student_menu():
    while True:
        system('color 2f')
        system('cls')
        print('\n'*4)
        print(Fore.YELLOW+Back.GREEN+" "*52+"STUDENT MENU")
        print(Fore.YELLOW+Back.GREEN+" "*43+"----------------------------")
        print(Fore.WHITE+Back.GREEN+" "*50+"1  Add New STUDENT")
        print(Fore.WHITE+Back.GREEN+" "*50+"2  Delete Student Record")
        print(Fore.WHITE+Back.GREEN+" "*50+"3  Search Student")
        print(Fore.WHITE+Back.GREEN+" "*50+"4  List Of Student")
        print(Fore.WHITE+Back.GREEN+" "*50+"5  Back to main menu")
        print(Fore.WHITE+Back.GREEN+" "*43+"---------------------------------")
        choice=int(input(Fore.YELLOW+Style.BRIGHT+Back.GREEN+" "*50+"Enter Your Choice ?"))
        if choice==1:
            add_student()
        elif choice==2:
            delete_student()
        elif choice==3:
            import search
            search.search_menu()
        elif choice==4:
            list_student()
        else:
            return

