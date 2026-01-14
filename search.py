from os import *
import sys
from colorama import *
import mysql.connector as cc
def search_by_rollno():
    n=int(input("Enter the rollno:"))
    con=cc.connect(host="localhost",user="root",password="2705",database="college",autocommit=True)
    cur=con.cursor()
    q="select*from student2 where rno=%s"
    val=(n,)
    cur.execute(q,val)
    row=cur.fetchone()
    if row==None:
        print(Fore.YELLOW+Style.BRIGHT+"Not found")
    else:
        print("Record found\n")
        print("-"*30)
        print("RNO    :",row[0])
        print("NAME   :",row[1])
        print("FANME  :",row[2])
        print("GENDER :",row[3])
        print("DOB    :",row[4])
        print("ADDRESS:",row[5])
        print("PHONE  :",row[6])
        print("COURSE :",row[7])
        print("SECTION:",row[8])
        print("-"*30)
    system('pause')    
def search_by_name():
    system('color 2f')
    system('cls')
    n=input("Enter the name:")
    print(Fore.WHITE+Style.BRIGHT+Back.GREEN+" "*50+"LIST OF STUDENTS")
    print('-'*120)
    print(Fore.WHITE+"%5s %15s %15s %8s %12s %15s %10s %6s %14s"%("RNO",'NAME','FNAME','GENDER','DOB','ADDRESS','PHONE','COURSE','SECTION'))
    print('-'*120)
    con=cc.connect(host='localhost',user='root',password='2705',db='college',autocommit='True')
    cur=con.cursor()
    q="select*from student2 where name=%s"
    va=(n,)
    cur.execute(q,va)
    for row in cur:
        print(Fore.WHITE+"%5s %15s %15s %8s %12s %15s %10s %16s %4s"%(row[0],row[1],row[2],row[3],row[4],row[5],row[6],row[7],row[8]))
    system('pause')    
def search_by_course():
    system('color 2f')
    system('cls')
    n=input("Enter the course:")
    print(Fore.WHITE+Style.BRIGHT+Back.GREEN+" "*50+"LIST OF STUDENTS")
    print('-'*120)
    print(Fore.WHITE+"%5s %15s %15s %8s %12s %15s %10s %6s %14s"%("RNO",'NAME','FNAME','GENDER','DOB','ADDRESS','PHONE','COURSE','SECTION'))
    print('-'*120)
    con=cc.connect(host='localhost',user='root',password='2705',db='college',autocommit='True')
    cur=con.cursor()
    q="select*from student2 where course=%s"
    va=(n,)
    cur.execute(q,va)
    for row in cur:
        print(Fore.WHITE+"%5s %15s %15s %8s %12s %15s %10s %16s %4s"%(row[0],row[1],row[2],row[3],row[4],row[5],row[6],row[7],row[8]))
    system('pause')   
def search_menu():
    while(True):
        system('color 2f')
        system('cls')
        print(Fore.YELLOW+Style.BRIGHT+Back.GREEN+"Search Record")
        print(Fore.YELLOW+Style.BRIGHT+Back.GREEN+"-"*30)
        print(Fore.YELLOW+Style.BRIGHT+Back.GREEN+"Search Roll no")
        print(Fore.YELLOW+Style.BRIGHT+Back.GREEN+"Search by Name")
        print(Fore.YELLOW+Style.BRIGHT+Back.GREEN+"Search by Course")
        print(Fore.YELLOW+Style.BRIGHT+Back.GREEN+"Back to Student Menu")
        print(Fore.YELLOW+Style.BRIGHT+Back.GREEN+"-"*30)
        choice=int(input("Enter Your Choice ?"))
        if choice==1:
            search_by_rollno()
        elif choice==2:
            search_by_name()
        elif choice==3:
            search_by_course()
        elif choice==4:
            return
    
