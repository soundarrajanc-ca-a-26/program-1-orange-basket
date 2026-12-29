class Orange:
# Constructor to initialize Orange objects
def __init__(self, color, weight):
self.color = color
self.weight = weight

# Method to display orange details
def display(self):
print(&quot;Orange Color:&quot;, self.color)
print(&quot;Orange Weight:&quot;, self.weight, &quot;grams&quot;)

class Basket:
# Constructor to initialize Basket objects
def __init__(self):
self.oranges = []

# Method to add an orange to the basket
def add_orange(self, orange):
self.oranges.append(orange)
print(orange.color, &quot;orange added to basket.&quot;)

# Method to display basket contents
def display_basket(self):
print(&quot;\nBasket Contents:&quot;)
for orange in self.oranges:
orange.display()

# Method to calculate total weight
def total_weight(self):
total = 0
for orange in self.oranges:
total += orange.weight
print(&quot;Total Weight:&quot;, total, &quot;grams&quot;)

# Creating Orange objects
orange1 = Orange(&quot;Red&quot;, 150)
orange2 = Orange(&quot;Green&quot;, 120)
orange3 = Orange(&quot;Orange&quot;, 180)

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
