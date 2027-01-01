class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description = ""):
        self.ledger.append({'amount':amount,'description':description})

    def withdraw(self, amount, description = ''):
        if self.check_funds(amount):
            self.ledger.append({'amount':-amount, 'description':description})
            return True
        return False

    def get_balance(self):
        return sum(entry['amount'] for entry in self.ledger)
        
    def transfer(self, amount, category):
        if self.withdraw(amount, f'Transfer to {category.name}'):
            category.deposit(amount, f'Transfer from {self.name}')
            return True
        return False

    def check_funds(self, amount):
        return amount <= self.get_balance()

    def __len__(self):
        return len(self.ledger)

    def __getitem__(self, index):
        return self.ledger[index]

    def __iter__(self):
        return iter(self.ledger)

    def __str__(self):
        title = f'{self.name[:30]:*^30}'
        lines = [title]

        for entry in self.ledger:
            desc = f"{entry['description'][:23]:<23}"
            amt = f"{entry['amount']:.2f}"[:7]
            lines.append(f'{desc}{amt:>7}')

        total_line = f'Total: {self.get_balance():.2f}'
        lines.append(f'{total_line:<30}')

        return '\n'.join(lines)

def create_spend_summary(categories):
    if not categories:
        return {}

    spend_by_category = {}
    for category in categories:
        spent = sum(-entry['amount'] for entry in category if entry['amount'] < 0)
        spend_by_category[category.name] = spent

    total_spent = sum(spend_by_category.values())

    if total_spent == 0:
        return {name: 0.0 for name in spend_by_category}

    return {
        name: round((spent/total_spent) * 100, 2)
        for name, spent in spend_by_category.items()
    }


food = Category('Food')
food.deposit(1000, 'initial deposit')
food.withdraw(10.15, 'groceries')
food.withdraw(15.89, 'restaurant and more food for dessert')
clothing = Category('Clothing')
food.transfer(50, clothing)
print(food)

food = Category('Food')
food.deposit(200)
food.withdraw(75)
clothing = Category('Clothing')
clothing.deposit(100)
clothing.withdraw(25)
print(create_spend_summary([food, clothing]))
