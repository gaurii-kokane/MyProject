class MenuManage:
    menu = {}

    def add_item(self):
        iid = input("Enter Item ID: ")
        name = input("Enter Item Name: ")
        price = int(input("Enter Price: ₹"))
        MenuManage.menu[iid] = {"name": name, "price": price}
        print(" Menu item added.")

    def show_menu(self):
        if not MenuManage.menu:
            print("No menu items available.")
            return
        print("\n--- MENU ---")
        for iid, item in MenuManage.menu.items():
            print(f"{iid}: {item['name']} - ₹{item['price']}")