life_expectancy_list = []
year_list = []
entity_list = []

year_of_interest = int(input("Enter the year of interest "))
print()

with open ("life-expectancy.csv") as expectancy_file:
    next(expectancy_file)
    for line in expectancy_file:
        
        parts = line.split(",")
        
        entity = entity_list.append(parts[0])
        code = parts[1]
        year = year_list.append(int(parts[2]))
        life_expectancy = life_expectancy_list.append(float(parts[3]))
        
        
largest = life_expectancy_list[0]

for i, value in enumerate(life_expectancy_list):
    if value > largest:
        largest = value
        index_of_max = i

year_of_max = year_list[index_of_max]
entity_involved = entity_list[index_of_max]

print(f"The overall max life expectancy is: {largest} from {entity_involved} in {year_of_max}")

smallest = life_expectancy_list[0]

for i, value in enumerate(life_expectancy_list):
    if value < smallest:
        smallest = value
        index_of_min = i
        
year_of_min = year_list[index_of_min]
entity_involved_for_min = entity_list[index_of_min]
print(f"The overall min life expectancy is: {smallest} from {entity_involved_for_min} in {year_of_min}")
print()

print(f"For the year {year_of_interest}:")

year_count = 0
sum_for_interest_year = 0
for i, year in enumerate(year_list):
    if year == year_of_interest:
        year_count += 1
        sum_for_interest_year += life_expectancy_list[i]

print(f"The average life expectancy across all countries was {sum_for_interest_year / year_count:.2f}")

# Find max life expectancy for the year of interest
max_for_interest_year = None
max_entity_for_year = None
for i, year in enumerate(year_list):
    if year == year_of_interest:
        if max_for_interest_year is None or life_expectancy_list[i] > max_for_interest_year:
            max_for_interest_year = life_expectancy_list[i]
            max_entity_for_year = entity_list[i]
    print(f"The max life expectancy was in {max_entity_for_year} with {max_for_interest_year}")

min_for_interest_year = None
min_entity_for_year = None
for i, year in enumerate(year_list):
    if year == year_of_interest:
        if min_for_interest_year is None or life_expectancy_list[i] < min_for_interest_year:
            min_for_interest_year = life_expectancy_list[i]
            min_entity_for_year = entity_list[i]

print(f"The min life expectancy was in {min_entity_for_year} with {min_for_interest_year}")