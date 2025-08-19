def calculate_discount(price,discount_percentage):
  if discount_percentage>=20:
           discount_amount=price*(
           discount_percentage/100)
           final_price=price-discount_amount
           return final_price
  else:
    
           return price

print  ( calculate_discount(340,30))


price=float(input("Enter a price:"))
discount_percentage=float(input("Enter a percentage discount:"))
discount_amount=price*(discount_percentage/100)
final_price=price-discount_amount
print(final_price)

