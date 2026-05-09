from Food_Items import FoodItem
from Menu import Menu
from Restaurant import Restaurant
from Users import Admin, Employee, Customer
from Orders import Order

restaurant_name = Restaurant("Sameeha's Delight")

def customer_menu():
    name = input('Enter your name: ')
    email = input('Enter your email: ')
    phone = input('Enter your phone number: ')
    address = input('Enter your address: ')

    customer = Customer(name=name, email=email, phone=phone, address=address)

    print(f'\nWelcome {customer.name}!!\n')

    while True:
        print('1. View Menu')
        print('2. Add to Cart')
        print('3. View Cart')
        print('4. Pay Bill')
        print('5. Exit')

        choice = input('Enter your choice: ')

        if choice == '1':
            customer.view_menu(restaurant_name)

        elif choice == '2':
            item_name = input('Enter item name: ')
            item_quantity = int(input('Enter item quantity: '))
            customer.add_to_cart(restaurant_name, item_name, item_quantity)

        elif choice == '3':
            customer.view_cart()

        elif choice == '4':
            customer.pay_bill()

        elif choice == '5':
            break

        else:
            print('Invalid choice!! Please try again.')
    
        print('\n')



def admin_menu():
    name = input('Enter your name: ')
    email = input('Enter your email: ')
    phone = input('Enter your phone number: ')
    address = input('Enter your address: ')

    admin = Admin(name=name, email=email, phone=phone, address=address)

    print(f'\nWelcome {admin.name}!!\n')

    while True:
        print('1. Add New Item')
        print('2. Add Employee')
        print('3. View Employees')
        print('4. Remove Item')
        print('5. View Items')
        print('6. Exit')

        choice = input('Enter your choice: ')

        if choice == '1':
            item_name = input('Enter item name: ')
            item_price = float(input('Enter item price: '))
            item_quantity = int(input('Enter item quantity: '))

            new_item = FoodItem(name=item_name, price=item_price, quantity=item_quantity)
            admin.add_new_item(restaurant_name, new_item)

        elif choice == '2':
            name = input('Enter employee name: ')
            email = input('Enter employee email: ')
            phone = input('Enter employee phone number: ')
            address = input('Enter employee address: ')
            age = int(input('Enter employee age: '))
            designation = input('Enter employee designation: ')
            salary = float(input('Enter employee salary: '))

            new_employee = Employee(name=name, email=email, phone=phone, address=address, age=age, designation=designation, salary=salary)
            admin.add_employee(restaurant_name, new_employee)

        elif choice == '3':
            admin.view_employee(restaurant_name)

        elif choice == '4':
            item_name = input('Enter item name to remove: ')
            item_to_remove = restaurant_name.menu.find_item(item_name)
            if item_to_remove:
                restaurant_name.menu.remove_menu_item(item_to_remove)
                print(f'{item_name} has been removed from the menu.')
            else:
                print('Item not found in the menu.')

        elif choice == '5':
            admin.view_menu(restaurant_name)

        elif choice == '6':
            break

        else:
            print('Invalid choice!! Please try again.')

        print('\n')


while True:
    print('Welcome to Sameeha\'s Delight!')
    print('1. Admin')
    print('2. Customer')
    print('3. Exit')

    user_choice = input('Enter your choice: ')

    if user_choice == '1':
        admin_menu()

    elif user_choice == '2':
        customer_menu()

    elif user_choice == '3':
        print('Thank you for visiting Sameeha\'s Delight! Goodbye!')
        break

    else:
        print('Invalid choice!! Please try again.')

    print('\n')