list = []

items = None

print("please enter the items of the shopping list (type: quit to finish):")
while items != "quit":
    items = input("Item: ").lower()


    if items != "quit":
        list.append(items)
print()
print("The shopping list is:")

for item in list:
    print(item.title())
          
print()
print("The shopping list with indexes is:")

for i in range(len(list)):
    item = list[i]
    print(f"{i}. {item.title()}")
print()

item_rem = int(input("Which item would you like to change? "))
new_item = input("What is the new item? ")
list[item_rem] = new_item
print()
print("The shopping list with indexes is:")
for i in range(len(list)):
    item = list[i]
    print(f"{i}. {item.title()}")