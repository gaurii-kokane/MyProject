from menu_manage import MenuManage

class CustomerUser:
    def __init__(self, customer):
        self.customer = customer

    def place_order(self):
        menu = MenuManage()
        menu.show_menu()
        while True:
            iid = input("Enter Item ID (or 'done'): ")
            if iid == 'done':
                break
            if iid in MenuManage.menu:
                qty = int(input("Enter Quantity: "))
                self.customer.orders.append((iid, qty))
            else:
                print(" Invalid ID.")
        print("Order placed. Please wait for the bill.")