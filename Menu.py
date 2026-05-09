class Menu:
    def __init__(self):
        self.items = []

    def add_menu_item(self, item):
        self.items.append(item)

    def find_item(self, item_name):
        for itm in self.items:
            if itm.name.lower() == item_name.lower():
                return itm
        return None
    
    def remove_item(self, item_name):
        itm = self.find_item(item_name)
        if itm:
            self.items.remove(itm)
            print('Item deleted!!')
        else:
            print('Item not found')

    def show_menu(self):
        print('--------- Menu ----------')
        print('Name\t Price\t Quantity')
        for itm in self.items:
            print(f'{itm.name}\t {itm.price}\t {itm.quantity}')