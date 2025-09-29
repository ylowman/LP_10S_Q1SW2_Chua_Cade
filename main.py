from pyscript import display
#Restaurant Order System (Python Data Types)

#String
restaurant_name = "Street Food Addict'z"
owner_name = "Cade Chua" 

#integer
year_since = 2025

#float
tax_rate = 0.05

#Boolean
has_delivery = True
is_dine_in = True
is_takeaway = False

#List
product_names=["Kwek Kwek", "Isaw", "Balut", "Fishball", "Banana Cue"]
beverages = ["Coke", "Sprite", "Royal", "Iced Tea", "Tubig"]

#Tuple
business_hours = ("10:00 AM - 10:00 PM")

#Dictionary
menu = {
    "Kwek Kwek": 15.00,
    "Isaw": 12.00,
    "Balut": 15.00,
    "Fishball": 9.00,
    "Banana Cue": 13.00,
}

#Set
common_allergens = {"nuts", "gluten", "dairy"}

#Display restaurant information
display(restaurant_name, target="name1")
display(f"Owner: {owner_name}", target="owner")
display(f"Established: {year_since}", target="since")
display(f"menu pricelist", target="heading1")  

#display menu items
display(product_names[0], target="prod1")
display(f"₱{menu['Kwek Kwek']:.2f}", target="price1")

display(product_names[1], target="prod2")
display(f"₱{menu['Isaw']:.2f}", target="price2")

display(product_names[2], target="prod3")
display(f"₱{menu['Balut']:.2f}", target="price3")

display(product_names[3], target="prod4")
display(f"₱{menu['Fishball']:.2f}", target="price4")

display(product_names[4], target="prod5")
display(f"₱{menu['Banana Cue']:.2f}", target="price5")



#display additional information
display(f"Open: {business_hours[0]} - {business_hours[1]}", target="openingHours")

#Display order type
display(f"Dine-in Available", target="orderType")