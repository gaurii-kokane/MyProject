from person import Person
from staff_manage import StaffManage
from menu_manage import MenuManage
from customer_manage import CustomerManage  


class Owner(Person):
    def __init__(self, name, age, mobile):
        super().__init__(name, age, mobile)
        self.staff = StaffManage()
        self.menu = MenuManage()
        self.cust = CustomerManage()

    def owner_panel(self):
        while True:
            print('''\n--- Owner Panel ---
1. Add Staff
2. Show Staff
3. Add Menu Item
4. Show Menu
5. View Customers
6. Generate Bill
7. Logout''')
            ch = input("Enter choice: ")
            if ch == "1":
                self.staff.add_staff()
            elif ch == "2":
                self.staff.show_staff()
            elif ch == "3":
                self.menu.add_item()
            elif ch == "4":
                self.menu.show_menu()
            elif ch == "5":
                self.cust.show_customers()
            elif ch == "6":
                cid = input("Enter Customer ID for billing: ")
                if cid in CustomerManage.customers:
                    self.generate_bill(CustomerManage.customers[cid])
                else:
                    print(" Customer not found.")
            elif ch == "7":
                break

    def generate_bill(self, customer):
        if not customer.orders:
            print("No orders placed by this customer.")
            return
        total = 0
        print("\n🧾 BILL")
        for oid, qty in customer.orders:
            item = MenuManage.menu[oid]
            amount = qty * item['price']
            print(f"{item['name']} x{qty} = ₹{amount}")
            total += amount
        gst = total * 0.05
        grand = total + gst
        print(f"Subtotal: ₹{total}, GST: ₹{gst}, Grand Total: ₹{grand}")
        pay = input("Pay via (1) Online or (2) Offline: ")
        print(" Payment successful. Thank you!")
        customer.orders.clear()