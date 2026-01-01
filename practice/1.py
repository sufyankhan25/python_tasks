# # dic_1={
# # 'Name':["John","Owais","Junaid"] ,
# # "RegID":[101,102,103],
# # }
# # print("Original Dictionary:")
# # print(dic_1)
# # print(dic_1.values())
# # print(dic_1.keys())


# Dict={}
# print("Empty Dictionary:")
# print(Dict)



# Dict1=dict({1:'cats',2:'dogs',3:'birds'})
# print(Dict1)
       


# user = input("Enter your name: ")

# grocery1 = int(input("Enter your grocery1: "))
# grocery2 = int(input("Enter your grocery2: "))
# grocery3 = int(input("Enter your grocery3: "))

# if grocery1 < 0 or grocery2 < 0 or grocery3 < 0:
#     print("Invalid number")
# else:
#     total = grocery1 + grocery2 + grocery3
#     print("Your total before discount:", total)

#     membership = input("Do you have a membership? (yes or no): ")

#     if membership.lower() == 'yes':
#         discount = total * 0.1
#         final_total = total - discount
#         print("Hello " + user + ", your total bill after discount is: " + str(final_total))
#     else:
#         print("Hello " + user + ", your total bill is: " + str(total))





# library=["harry Potter","Wednesday","the hallowen"]

# choice=int(input("enter your choice 1/2/3"))

# newbook=input("enter book name")
# if choice == 1:
#     if  newbook is library[0] or newbook is library[1] or newbook is library[2]:
#       print("book already in library")
#     else:
#         library.append(newbook)
#         print(f"print update book library : {library}")
# elif choice == 2:
#     if newbook is library[0] or newbook is library[1] or newbook is library[2]:
#             print("book is available")     
# elif choice == 3:
#     name=input("Enter the name of boook to remove")
#     if name is library[0]:
#         library.remove(library[0])
#         print(library)
#     elif name is library[1]:
#         library.remove(library[1])
#         print(library)
#     elif  name is library[2]:
#         library.remove(library[2])
#         print(library)
#     else:
#         print("book is not found in library")
#         print("updated library" , library)
# else:
#     print("Enter the invlaid choic")        




# username=input("Enter userName : ")
# password=input("Enter your password :")
# if username == 'admin' and password == '123':
#     print("sucessfully enter in admin panel")
# else:
#     print("invalid password or user")   



# fruits = input("Enter fruit names: ")
# tupless_fruit = tuple( fruit.strip() for fruit in fruits.split(','))
# print(tupless_fruit)

# fruits_search = input("Enter fruit name which you want to search: ").strip()
# if fruits_search in tupless_fruit:
#     loc = tupless_fruit.index(fruits_search)
#     print(f"Found at position: {loc}")
# else:
#     print("not in the tuples")


lists=[]

for i in range(5):
    list_info =input(f"Enter your list {i+1} ")
    lists.append(i)
print(lists)    









