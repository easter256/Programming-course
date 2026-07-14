salary_list = []
name_list = []
title_list = []
id_list = []
with open("employees.csv") as storage:
    for line in storage:
        parts = line.split(",")
        name = name_list.append(parts[0].lower())
        title = title_list.append(parts[1])
        salary = salary_list.append(int(parts[2]))
        id = id_list.append(parts[3])
print("Welcome to Building Trust")   
print()
print("Select options below:")
print("1. View Employees")
print("2. Calculate Annual Income")
print("3. Calculate Total monthly salary")
print("4. View employee details")
print("Press 0 to quit")
print()

option = int(input("Select: "))

while option != 0:
    if option == 1:
        for i, name in enumerate(name_list):
            dis_index = i
            print(f"{id_list[dis_index]} {name_list[dis_index].title()}, {title_list[dis_index].title()}")
            
    elif option == 2:
        total = 0
        for salary in enumerate(salary_list):
            total += salary
        print(f"Total Annual Salaries for all Employees is UGX{total * 12}")
        
    elif option == 3:
        total = 0
        for salary in enumerate(salary_list):
            total += salary
        print(f"Total Monthly Salaries for all Employees is UGX{total}")
        
    elif option == 4:
        search = input("Enter Employees Name: ").lower()
        for i, name in enumerate(name_list):
            if search == name:
                dis_index = i
                print(f"{title_list[dis_index].title()} {name_list[dis_index].title()} with ID:{id_list[dis_index]} earns UGX{salary_list[dis_index]}/= per month.")
                
    else:
        print("Invalid option!")
