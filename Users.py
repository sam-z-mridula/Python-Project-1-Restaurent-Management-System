# Customer
# Employee
# Admin

from abc import ABC
from Orders import Order

class User(ABC):
    def __init__(self, name, email, phone, address):
        self.name = name
        self.email = email
        self.phone = phone
        self.address = address

class Customer(User):
    def __init__(self, name, email, phone, address):
        super().__init__(name, email, phone, address)
        self.cart = Order()

    def view_menu(self, restaurant):
        restaurant.menu.show_menu()

    def add_to_cart(self, restaurant, itm_name, itm_quantity):
        itm = restaurant.menu.find_item(itm_name)
        if itm:
            if itm.quantity < itm_quantity:
                print(f'\nSorry, only {itm.quantity} items available!!\n')
                return
            itm.quantity = itm_quantity
            self.cart.add_item(itm)
            print('Item Added')
        else:
            print('Item not found')

    def view_cart(self):
        print('-------- YOUR CART -------')
        print('Name \t Price \t Quantity')
        for itm, quantity in self.cart.items.items():
            print(f'{itm.name} \t {itm.price} \t {quantity}')
        print(f"Total Price: {self.cart.total_price}")

    def pay_bill(self):
        print(f'Total {self.cart.total_price} paid successfully!!')
        self.cart.clear()

class Employee(User):
    def __init__(self, name, email, phone, address, age, designation, salary):
        super().__init__(name, email, phone, address)
        self.age = age
        self.designation = designation
        self.salary = salary

class Admin(User):
    def __init__(self, name, email, phone, address):
        super().__init__(name, email, phone, address)

    def add_employee(self, restaurant, employee):
        restaurant.add_employee(employee)
        # print(f'\n{name} has been added!!')
    
    def view_employee(self, restaurant):
        restaurant.view_employee()

    def add_new_item(self, restaurant, item):
        restaurant.menu.add_menu_item(item)

    def remove_item(self, restaurant, item):
        restaurant.menu.remove_item(item)

    def view_menu(self, restaurant):
        restaurant.menu.show_menu()

# adm = Admin('Sameeha', 's@gmail.com', '01950-377978', 'Rajshahi')
# emp1 = Employee('tai', 'tai@gmail.com', '01291-450228', 'Naugaon', 21, 'cashier', 10000)
# emp2 = Employee('Sumi', 'sum@gmail.com', '983457-94050', 'Savar', 20, 'Programmer', 50000)
# res = Restaurant('Pizza Hut')

# res.add_employee(emp1)
# res.add_employee(emp2)

# adm.view_employee(res)
# print('\n')

# mn = Menu()
# it1 = FoodItem('Pizza', 780, 50)
# it2 = FoodItem('Burger', 150, 30)
# adm.add_new_item(res, it1)
# adm.add_new_item(res, it2)

# print('*******MAIN MENU*******')
# res.menu.show_menu()
# print('\n')

# cust1 = Customer('Rahim', 'r@gmail.com', '9844500', 'Dhaka')
# print('*******CUSTOMER MENU*******')
# cust1.view_menu(res)

# itm_name = input('Enter item name: ')
# itm_qnt = int(input('Enter item quantity: '))

# cust1.add_to_cart(res, itm_name, itm_qnt)
# cust1.view_cart()