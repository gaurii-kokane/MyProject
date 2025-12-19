from owner import Owner
from customer_manage import CustomerManage
from customer_User import CustomerUser

cm = CustomerManage()

ch = 0
while ch != "4":
    print('''WELCOME TO THE SONGADYA RESTAURANT
1. Owner Login
2. Customer Registration
3. Customer Login
4. Exit''')
    ch = input("Enter your choice: ")
    if ch == "1":
        username = input("Enter username: ")
        passwor = input("Enter password: ")
        
        if username == "songadya" and passwor == "song756":
            print("Login successful!")
            o = Owner("Admin", 30, "9999999999")
            o.owner_panel()
            
        else:
            print("Invalid username or password")
    elif ch == "2":
        cm.register()
    elif ch == "3":
        user = cm.login()
        if user:
            cu = CustomerUser(user)
            cu.place_order()
    elif ch == "4":
        print("Thank you for visiting Songadya Restaurant!")
    else:
        print("Invalid choice, please try again.")