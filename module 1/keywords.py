def calculate_change(paid,price):
    change=paid-price
    return change
snack_price= 25
print("snack wedding machine")
print(f"this is a snack cost")
print("accented coins:1,5,15,25\n")
total_amount =0
coins_inserted = 0
while True:
   coin = int(input("Insert a coin (1, 5, 10, or 25): "))
   if coin != 1 and coin != 5 and coin != 10 and coin != 25:
       print("Invalid coin, try again!\n")
       continue
   total_amount += coin
   coins_inserted += 1
   print(f"Inserted {coin}. Total so far: {total_amount}\n")
   if total_amount>=snack_price:
       print("enough money inserted")
       break
   change_due = calculate_change(total_amount,snack_price)
   if change_due==0:
       pass
   else:
       print("here is your change")

