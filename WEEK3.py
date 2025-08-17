#Create a function named calculate_discount(price, discount_percent) that calculates the final price after applying a discount. The function should take the original price (price) and the discount percentage (discount_percent) as parameters. If the discount is 20% or higher, apply the discount; otherwise, return the original price.uu
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount = price * discount_percent/100
        final_price = price - discount
        return final_price
    else:
        return price
    
#Using the calculate_discount function, prompt the user to enter the original price of an item and the discount percentage. Print the final price after applying the discount, or if no discount was applied, print the original price.
original_price = float(input("enter the original price: "))
discount_percentage = float(input("enter the discount percentage: "))

final_price = calculate_discount(original_price, discount_percentage)
if final_price != original_price:
    print(f"The final price after applying{discount_percentage}% discount is: {final_price}")
else:
    print(f"No discount applied. The  price is: {original_price}")
