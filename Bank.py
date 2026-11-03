import mysql.connector as sql
import random
con=sql.connect(host='localhost',user='root',password='MySql.00',database='Bank')
cur=con.cursor()
while True:
    print('1.Register \n2.Login \n3.Exit \n4.Show Users ')
    x=int(input('Enter your choice ==> '))
    if x==1:
        print('-----Registering New Account-----\n\n')
        name=input('Enter your name ==> ')
        pin=int(input('Set a secure PIN ==> '))
        acc_no=random.randint(1111,9999)
        cur.execute('select acc_no from record')
        a=cur.fetchall()
        cur.execute('select name from record')
        b=cur.fetchall()
        if (name,) not in b and (acc_no,) not in a:
            cur.execute(f'insert into record (acc_no,name,pin) values (%s,%s,%s)',(acc_no,name,pin))
            print(f'your Account number ==> {acc_no} ')
            cur.execute(f'insert into pass_book (acc_no,bal) values (%s,0)',(acc_no,))
            con.commit()
            print('---Registered Successfully---\n\n')
        else:
            print('\n---Account Already Exist---')
            continue
    elif x==2:
        print('-----Signing In Account-----\n\n')
        acc_no=int(input('Enter your Account Number ==> '))
        pin=int(input('Enter your PIN ==> '))
        cur.execute(f'select acc_no from record where acc_no=%s and pin=%s',(acc_no,pin))
        acc_no=cur.fetchone()
        if acc_no:
            acc_no=acc_no[0]
            print('---Login Successfully---\n\n')
        else:
            print('Invalid Account Number or Password \n\n')
            continue
    elif x==3:
        break
    elif x==4:
        cur.execute('select acc_no,name from record')
        for i in cur.fetchall():
            print(f'{i[0]} | {i[1]}')
        print()
        continue
    else:
        print('Enter correct option (1/2/3). ')
        continue
    while True:
        print('1.Deposit Money \n2.Withdraw Money \n3.Check Balace \n4.Log Out \n5.Close Account \n\n')
        x=int(input('Enter your choice ==> '))
        if x==1:
            amount=int(input('Enter the Amount to deposit ==> '))
            cur.execute('update pass_book set bal=bal+%s where acc_no=%s',(amount,acc_no))
            con.commit()
            print(f'---Successfully Deposit {amount} in your Account---\n\n')
        elif x==2:
            amount=int(input('Enter the Amount to withdrawal  ==> '))
            cur.execute('select bal from pass_book where acc_no=%s',(acc_no,))
            bal=cur.fetchone()[0]
            if bal>amount:
                cur.execute('update pass_book set bal=bal-%s where acc_no=%s',(amount,acc_no))
                con.commit()
                print(f'---Successfully withdraw {amount} from your Account---\n\n')
            else:
                print('!!! No Enough Balance !!!\n\n')
        elif x==3:
            cur.execute('select bal from pass_book where acc_no=%s',(acc_no,))
            bal=cur.fetchone()[0]
            print(f'Your Bank balance ==>  {bal}\n\n')
        elif x==4:
            input('Are you sure to Log out ?\nPress Enter')
            break
        elif x==5:
            if input('Are you sure to delete your account (y/n) ')=='y':
                cur.execute('delete from record where acc_no=%s',(acc_no,))
            con.commit()
            print('----------Your Bank Account deleted permanently----------\n\n')
            break
        else:
            print('Enter correct option (1/2/3/4/5). \n\n')
        
