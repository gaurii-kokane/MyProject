class StaffManage:
    staff_list = {}

    def add_staff(self):
        sid = input("Enter Staff ID: ")
        name = input("Enter Staff Name: ")
        role = input("Enter Role: ")
        StaffManage.staff_list[sid] = {"name": name, "role": role}
        print(" Staff added.")

    def show_staff(self):
        if not StaffManage.staff_list:
            print("No staff members added yet.")
            return
        print("\n--- Staff List ---")
        for sid, s in StaffManage.staff_list.items():
            print(f"ID: {sid}, Name: {s['name']}, Role: {s['role']}")