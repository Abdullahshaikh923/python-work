def greet_customer():
    print("welcome to lemonade stand")
    print("fresh lemonade")
greet_customer()
price_cup=float(input("enter the price of cup"))
cups_sold=int(input("enter the cups sold"))
def calculate_total(price,cups):
    total=price*cups
    return total
total_cost=calculate_total(price_cup,cups_sold)
amount=float(input("enter the amount paid by customer"))
def thank_you_message(cups):
    if cups>=5:
        print("wow it is big order")
    else:
        print("thank you for shopping")
clossing=thank_you_message(cups_sold)
print(price_cup)
print(amount)
print(total_cost)