# I added a program that asks the user if he/she wants to buy a match tire
# and if yes it asks the a phone number and logs it to the file volume.txt

import math
from datetime import datetime
current_date_and_time = datetime.now()

tire_width = int(input("Enter the width of the tire in mm (ex 205): "))
aspect_ratio = int(input("Enter the aspect ratio of the tire (ex 60): "))
diameter = int(input("Enter the diameter of the wheel in inches (ex 15): "))

volume = (math.pi * (tire_width * tire_width) * aspect_ratio) * (tire_width * aspect_ratio + 2540 * diameter) / 10000000000

with open("volumes.txt", "at") as volume_file:
    print(f"{current_date_and_time:%Y-%m-%d}, {tire_width}, {aspect_ratio}, {diameter}, {volume:.2f}", file=volume_file)
    
print(f"The approximate volume is {volume:.2f} liters")
print()

if tire_width == 225 and aspect_ratio == 65 and diameter == 17:
    print(f"The tire with size {tire_width}/{aspect_ratio}R{diameter} costs $150")
    choice = input("Would you like to buy the tire? ").lower()
    if choice == "yes":
        contact = input("Enter your Phone number: ")
        with open("volumes.txt", "at") as volume_file:
            print(contact, file=volume_file)
elif tire_width == 215 and aspect_ratio == 55 and diameter == 17:
    print(f"The tire with size {tire_width}/{aspect_ratio}R{diameter} costs $120")
    choice = input("Would you like to buy the tire? ").lower()
    if choice == "yes":
        contact = input("Enter your Phone number: ")
        with open("volumes.txt", "at") as volume_file:
            print(contact, file=volume_file)
elif tire_width == 265 and aspect_ratio == 70 and diameter == 17:
    print(f"The tire with size {tire_width}/{aspect_ratio}R{diameter} costs $300")
    choice = input("Would you like to buy the tire? ").lower()
    if choice == "yes":
        contact = input("Enter your Phone number: ")
        with open("volumes.txt", "at") as volume_file:
            print(contact, file=volume_file)
elif tire_width == 195 and aspect_ratio == 65 and diameter == 15:
    print(f"The tire with size {tire_width}/{aspect_ratio}R{diameter} costs $100")
    choice = input("Would you like to buy the tire? ").lower()
    if choice == "yes":
        contact = input("Enter your Phone number: ")
        with open("volumes.txt", "at") as volume_file:
            print(contact, file=volume_file)
else:
    print("No match found!")