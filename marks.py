from os import *
import sys
from colorama import *
import mysql.connector as cc
def marks_entry():
    system('color 4f')
    system('cls')
    print(Fore.WHITE+Style.BRIGHT+Back.BLUE+"MARKS ENTRY")
    print('-'*50)
    RNO=int(input("Enter the RNO:"))
    s1=input("Enter Subject1 :")
    s2=input("Enter Subject2 :")
    s3=input("Enter Subject3 :")
    s4=input("Enter Subject4 :")
    s5=input("Enter Subject5 :")
    m1=int(input("Enter Subject1 Marks :"))
    m2=int(input("Enter Subject2 Marks :"))
    m3=int(input("Enter Subject3 Marks :"))
    m4=int(input("Enter Subject4 Marks :"))
    m5=int(input("Enter Subject5 Marks :"))
    tm=m1+m2+m3+m4+m5
    p=tm*100/500
    if p>=80:
        g='A'
    elif p>=60:
        g='B'
    elif p>=40:
        g='C'
    else:
        'F'
    con=cc.connect(host="localhost",user="root",password="2705",database="college",autocommit=True)
    cur=con.cursor()
    q="insert into marks values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)";
    val=(RNO,s1,s2,s3,s4,s5,m1,m2,m3,m4,m5,tm,p,g)
    cur.execute(q,val)
    con.close()
    print("Successfully Saved")
    system('pause')
def delete_marks_entry():
    system('color 3f')
    system('cls')
    print(Fore.YELLOW+Style.BRIGHT+"DELETE MARKS ENTRY")
    print(Fore.YELLOW+Style.BRIGHT+"-"*40)
    n=int(input("Enter RNO:"))
    con=cc.connect(host='localhost',user='root',password='2705',db='college',autocommit='True')
    cur=con.cursor()
    q="select*from marks where RNO=%s"
    val=(n,)
    cur.execute(q,val)
    row=cur.fetchone()
    if row==None:
        print(Fore.YELLOW+Style.BRIGHT+"Not found")
    else:
        print("Marks Details\n")
        print("-"*30)
        print("RNO :",row[0])
        print(row[1]," : ",row[6])
        print(row[2]," : ",row[7])
        print(row[3]," : ",row[8])      
        print(row[4]," : ",row[9])
        print(row[5]," : ",row[10])
        print("TOTAL MARKS : ",row[11])
        print("PERCENTAGE  :",row[12])
        print("GRADE       :",row[13])
        print("-"*40)
        ch=input("Delete it Y/N ?")
        if ch in 'yY':
            q="delete from marks where RNO=%s"
            cur.execute(q,val)
            print()
            print('Successfully Deleted')
            system('pause')
def edit_marks_entry():
    system('color 3f')
    system('cls')
    print(Fore.YELLOW+Style.BRIGHT+"EDIT MARKS ENTRY")
    print(Fore.YELLOW+Style.BRIGHT+"-"*40)
    n=int(input("Enter RNO:"))
    con=cc.connect(host='localhost',user='root',password='2705',db='college',autocommit='True')
    cur=con.cursor()
    q="select*from marks where RNO=%s"
    val=(n,)
    cur.execute(q,val)
    row=cur.fetchone()
    if row==None:
        print(Fore.YELLOW+Style.BRIGHT+"Not found")
    else:
        print("Marks Details\n")
        print("-"*30)
        print("RNO         :",row[0])
        print("Subject1    : ",row[1],"Marks : ",row[6])
        print("Subject2    : ",row[2],"Marks : ",row[7])
        print("Subject3    : ",row[3],"Marks : ",row[8])      
        print("Subject4    : ",row[4],"Marks : ",row[9])
        print("Subject5    : ",row[5],"Marks : ",row[10])
        print("TOTAL MARKS : ",row[11])
        print("PERCENTAGE  :",row[12])
        print("GRADE       :",row[13])
        print("-"*40)
        ch=input("Edit it Y/N ?")
        if ch in 'yY':
            s1=input("Enter Subject1 :")
            m1=int(input("Enter Marks:"))
            s2=input("Enter Subject2 :")
            m2=int(input("Enter Marks:"))
            s3=input("Enter Subject3 :")
            m3=int(input("Enter Marks:"))
            s4=input("Enter Subject4 :")
            m4=int(input("Enter Marks:"))
            s5=input("Enter Subject5 :")
            m5=int(input("Enter Marks:"))
            tm=m1+m2+m3+m4+m5
            p=tm*100/500
            if p>=80:
                g='A'
            elif p>=60:
                g='B'
            elif p>=40:
                g='C'
            else:
                'F'
            q="update marks set SUB1=%s, SUB2=%s, SUB3=%s, Sub4=%s, SUB5=%s, MARKS1=%s, MARKS2=%s, MARKS3=%s, MARKS4=%s, MARKS5=%s, TOTAL=%s, PERCENTAGE=%s, GRADE=%s where RNO=%s"
            val=(s1,s2,s3,s4,s5,m1,m2,m3,m4,m5,tm,p,g,n)
            cur.execute(q,val)
            print()
            print('Successfully Updated')
            system('pause')
            
def search_marks_entry():
    system('color 3f')
    system('cls')
    print(Fore.YELLOW+Style.BRIGHT+"SEARCH MARKS ENTRY")
    print(Fore.YELLOW+Style.BRIGHT+"-"*40)
    n=int(input("Enter RNO:"))
    con=cc.connect(host='localhost',user='root',password='2705',db='college',autocommit='True')
    cur=con.cursor()
    q="select*from marks where RNO=%s"
    val=(n,)
    cur.execute(q,val)
    row=cur.fetchone()
    if row==None:
        print(Fore.YELLOW+Style.BRIGHT+"Not found")
    else:
        print("Marks Details\n")
        print("-"*30)
        print("RNO         :",row[0])
        print("Subject1    : ",row[1],"Marks : ",row[6])
        print("Subject2    : ",row[2],"Marks : ",row[7])
        print("Subject3    : ",row[3],"Marks : ",row[8])      
        print("Subject4    : ",row[4],"Marks : ",row[9])
        print("Subject5    : ",row[5],"Marks : ",row[10])
        print("TOTAL MARKS : ",row[11])
        print("PERCENTAGE  :",row[12])
        print("GRADE       :",row[13])
        print("-"*40)
        system('pause')
            
def list_marks_entry():
    system('color 2f')
    system('cls')
    print(Fore.WHITE+Style.BRIGHT+Back.GREEN+" "*50+"LIST OF Marks Entry")
    print('-'*120)
    print(Fore.WHITE+"%20s %20s %20s %20s"%("RNO",'TOTAL MARKS','PERCENTAGE','GRADE'))
    print('-'*120)
    con=cc.connect(host='localhost',user='root',password='2705',db='college',autocommit='True')
    cur=con.cursor()
    q="select*from marks"
    cur.execute(q)
    for row in cur:
        print(Fore.WHITE+"%20s %20s %20s %20s"%(row[0],row[11],row[12],row[13]))
    system('pause')   
def marks_menu():
    while True:
        system('color 4f')
        system('cls')
        print('\n'*4)
        print(Fore.YELLOW+Style.BRIGHT+Back.RED+" "*52+"MARKS ENTRY MENU")
        print(Fore.YELLOW+Back.RED+" "*43+"----------------------------")
        print(Fore.WHITE+Back.RED+" "*50+"1  Marks Entry")
        print(Fore.WHITE+Back.RED+" "*50+"2  Delete Marks Entry")
        print(Fore.WHITE+Back.RED+" "*50+"3  Edit Marks Entry")
        print(Fore.WHITE+Back.RED+" "*50+"4  Search Marks Entry")
        print(Fore.WHITE+Back.RED+" "*50+"5  List Of Marks Entry")
        print(Fore.WHITE+Back.RED+" "*50+"6  Back to main menu")
        print(Fore.WHITE+Back.RED+" "*43+"---------------------------------")
        choice=int(input(Fore.YELLOW+Style.BRIGHT+Back.RED+" "*50+"Enter Your Choice ?"))
        if choice==1:
            marks_entry()
        elif choice==2:
            delete_marks_entry()
        elif choice==3:
            edit_marks_entry()
        elif choice==4:
            search_marks_entry()
        elif choice==5:
            list_marks_entry()
        else:
            sys.exit()
marks_menu()
