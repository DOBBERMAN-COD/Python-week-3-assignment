#this code is a function to calculate discount
def calculate_discount(price,discount_percent):
  if discount_percent >=20:
    discount_amount =price * (discount_percent / 100)
    final_price=price -discount_amount
    return final_price
  else:
    return price
  
  #Prompts user for input
  price=float(input("Enter the original price of the item:"))
  discount_percent=float(input("Enter the discount percentage:"))

  #Print results
  if discount_percent >=20:
    print(f"The final price after (discount_percent)% discount is: {final_price}")
  else:
    print(f"No discount applied. The price remains : {final_price}")