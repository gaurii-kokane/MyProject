from customer_r import Customer

class CustomerManage:
    customers={}
    def register(self):
        cid=input("enter the customer id:")
        name=input("enter the customer name:")
        age=input("enter the customer age:")
        mobile=input("enter the customer mobileno:")
        password=input("enter the customer password:")
        c=Customer(cid,name,age,mobile,password)
        CustomerManage.customers[cid]=c
        print("registration successful. please log in")
    def login(self):
        cid=input("enter the customer id:")
        password=input("enter the customer password:")
        if cid in CustomerManage.customers and CustomerManage.customers[cid].password == password:
            print("login successful")
            return CustomerManage.customers[cid]
        else:
            print("invalid login")
            return None
    def show_customers(self):
        if not CustomerManage.customers:
            print("no customer registered")
            return
        print("registered customers:")
        for c in CustomerManage.customers.values():
            print(f"ID: {c.cid}, Name: {c.name}, Age: {c.age}, Mobile: {c.mobile}")
