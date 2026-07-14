#I applied a discount of 2% if te total price is less than $10 and a discount o 5% when the totalmprice is greater than $10
print("Welcome to the Shopping Cart Program!")
print()

#Create empty lists
items = []
prices = []

action = None

#Create the while loop to continue iterating if not quit
while action != 5:
    
    #Print the options list
    print("Please select one of the following:")
    print("1. Add item")
    print("2. View cart")
    print("3. Remove item")
    print("4. Compute total")
    print("5. Quit")
    action = int(input("Please enter an action: "))
    
    
    #Indent the main if statement
    
    if action != 5:
        
        #Indent the if sataement for option 1
        if action == 1:
            item = input("What item would you like to add? ")
            items.append(item)
            prices.append(float(input(f"What is the price of '{item.title()}'? ")))
            print(f"'{item.title()}' has been added to the cart.")
            print()
            
        #Option 2
        elif action == 2:
            print("The contents of the shopping cart are:")
            index = 0
            for i in range(len(items)):
                index = 1 + i
                item = items[i]
                price = prices[i]

                print(f"{index}. {item.title()} - ${price:.2f}")
            print()
            
        #Option 3
        elif action == 3:
            print("The contents of the shopping cart are:")
            index = 1
            
            for i in range(len(items)):
                index = 1 + i
                item = items[i]
                price = prices[i]
                print(f"{index}. {item.title()} - ${price:.2f}")
            print()
            index_rem = int(input("Which item would you like to remove? "))
            item_remove = items.pop(index_rem - 1)
            price_remove = prices.pop(index_rem - 1)
            print("Item removed.")
            
            #Option 4
        elif action == 4:
            total_price = 0
            for price in prices:
                total_price += price
            
            #Discount Application
            discount = 0
            if total_price >= 10:
                discount = 5
            else:
                discount = 2
            print(f"A discount of {discount}% was applied")
            discounted_price = (discount / 100) * total_price
            print(f"The total price of the items in the shopping cart is ${total_price - discounted_price:.2f}")
            print()
            
        #Else statement
        else:
            print("Invalid choice")
            print()
print("Thank you. Goodbye.")