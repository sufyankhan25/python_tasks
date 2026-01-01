name = input("Enter your name: ")

grocery1= int(input("Enter first grocery Price: "))
grocery2= int(input("Enter second grocery Price: "))  
grocery3= int(input("Enter third grocery Price: "))
if grocery1 < 0 or grocery2 < 0 or grocery3 < 0:
    print("Invalid input(input")
else:
    price = grocery1 + grocery2 + grocery3  
    print("Total price is: ", price)

membership=input("Are you a member? (yes/no): ").lower()

if membership == "yes":
    discount = price * 0.1  
    final_price = price - discount  
    print(f"Hello {name}, your final price after 10% membership discount is: {final_price}")
else:
    print(f"Hello {name}, your final price is: {price}")