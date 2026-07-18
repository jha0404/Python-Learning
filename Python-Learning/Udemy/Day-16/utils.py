class resources:
    def __init__(self):
        self.water = 300
        self.milk = 200
        self.coffee = 100
        self.sugar = 100
    def report(self):
        print(f"Water: {self.water}ml")
        print(f"Milk: {self.milk}ml")
        print(f"Coffee: {self.coffee}g")
        print(f"Sugar: {self.sugar}g")
    
    def is_sufficient(self, drink):
        return self.water >= drink["water"] and self.milk >= drink["milk"] and self.coffee >= drink["coffee"] and self.sugar >= drink["sugar"]
    
    def deduct_resources(self, drink):
        if self.is_sufficient(drink):
            self.water -= drink["water"]
            self.milk -= drink["milk"]
            self.coffee -= drink["coffee"]
            self.sugar -= drink["sugar"]
            return True
        else:
            return False

class menu:
    def __init__(self):
        self.menu = {
            "espresso": {"water": 50, "milk": 0, "coffee": 18, "sugar": 0},
            "latte": {"water": 200, "milk": 150, "coffee": 24, "sugar": 0},
            "cappuccino": {"water": 250, "milk": 100, "coffee": 24, "sugar": 0}
        }
    def get_item(self, item):
        return self.menu[item]
    
    def ingredients(self, item):
        return self.menu[item]["water"], self.menu[item]["milk"], self.menu[item]["coffee"], self.menu[item]["sugar"]

class itemCost:
    def __init__(self):  
        self.itemCost = {
            "latte": 100,
            "cappuccino": 200,
            "espresso": 300
        }
    def report(self):
        print(f"Item Cost: {self.itemCost}")
    def get_cost(self, item):
        return self.itemCost[item]

class money:
    def __init__(self):
        self.money=0
    def add_money(self, amount):
        self.money += amount
    def deduct_money(self, amount):
        self.money -= amount
    def get_money(self):
        return self.money
    def is_sufficient(self, amount, itemCost):
        return amount >= itemCost
    def make_payment(self, amount, itemCost):
        if self.is_sufficient(amount, itemCost):
            self.add_money(amount)
            return True,self.get_change(amount, itemCost)
        else:
            return False,0
    def get_change(self, amount, itemCost):
        return amount - itemCost
    def get_total_money(self):
        return self.money
    