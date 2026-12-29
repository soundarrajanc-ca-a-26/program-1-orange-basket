class Orange:
    # Constructor to initialize Orange objects
    def __init__(self, color, weight):
        self.color = color
        self.weight = weight

    # Method to display orange details
    def display(self):
        print("Orange Color:", self.color)
        print("Orange Weight:", self.weight, "grams")


class Basket:
    # Constructor to initialize Basket objects
    def __init__(self):
        self.oranges = []

    # Method to add an orange to the basket
    def add_orange(self, orange):
        self.oranges.append(orange)
        print(orange.color, "orange added to basket.")

    # Method to display basket contents
    def display_basket(self):
        print("\nBasket Contents:")
        for orange in self.oranges:
            orange.display()

    # Method to calculate total weight
    def total_weight(self):
        total = 0
        for orange in self.oranges:
            total += orange.weight
        print("Total Weight:", total, "grams")


# Creating Orange objects
orange1 = Orange("Red", 150)
orange2 = Orange("Green", 120)
orange3 = Orange("Orange", 180)

# Creating a Basket object
basket = Basket()

# Interaction between objects
basket.add_orange(orange1)
basket.add_orange(orange2)
basket.add_orange(orange3)

# Displaying basket details
basket.display_basket()

# Calculating total weight
basket.total_weight()
