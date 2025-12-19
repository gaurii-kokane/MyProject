from person import Person

class Customer:
    def __init__(self, cid, name, age, mobile, password):
        super().__init__(name, age, mobile)
        self.cid = cid
        self.password = password
        self.orders = []