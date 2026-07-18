from utils import resources, menu, itemCost, money

class coffeeMaker:
    def __init__(self):
        self.resources = resources()
        self.menu = menu()
        self.itemCost = itemCost()
        self.money = money()
    def report(self):
        self.resources.report()
        self.itemCost.report()
    def make_coffee(self, item, payment):
        if self.resources.is_sufficient(self.menu.get_item(item)) and self.money.is_sufficient(payment, self.itemCost.get_cost(item)):
            bool,change = self.money.make_payment(payment, self.itemCost.get_cost(item))
            self.resources.deduct_resources(self.menu.get_item(item))
            return True,change
        else:
            return False,0