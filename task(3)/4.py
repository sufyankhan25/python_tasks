fruits_list = ()

while len(fruits_list) < 5:
    fruit = input("Enter fruit name: ").strip()
    fruits_list += (fruit,)

print("\nCurrent Inventory:", fruits_list)

remove_fruit = input("Enter the fruit you want to remove: ").strip()
new_fruit = input("Enter the new fruit to add: ").strip()

temp_list = list(fruits_list)
if remove_fruit in temp_list:
    temp_list.remove(remove_fruit)
temp_list.append(new_fruit)
fruits_list = tuple(temp_list)

print("\nUpdated Inventory:", fruits_list)
