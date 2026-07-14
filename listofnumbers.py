print("Enter a list of numbers, type 0 when finished.")
#create an empty list to store the numbers
list_of_nums = []

number = None

while number != 0:
    number = int(input("Enter number: "))
    if number != 0:
        list_of_nums.append(number)
     
sum = 0   
for i in list_of_nums:
    sum += i
print(f"The sum is: {sum}")
print(f"The average is: {sum / len(list_of_nums)}")

largest = 0
for number in list_of_nums:
    if number > largest:
        largest = number
print(f"The largest number is: {largest}")

smallest = 99999999999999999999
for number in list_of_nums:
    if number > 0 and number < smallest:
        smallest = number
print(f"The smallest positive number is: {smallest}")