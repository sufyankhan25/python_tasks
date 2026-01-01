account_number = "NYC1045689"

region_code = account_number[0:3]
branch_code = account_number[3:5]
customer_number = account_number[5:]

print("Region Code:", region_code)
print("Branch Code:", branch_code)
print("Customer Number:", customer_number)

accounts = ["NYC1045689", "NYC1056789", "LAX2045678", "CHI3047890", "LAX2054321"]

print("\nAccounts in NYC region:")
for acc in accounts:
    if acc[0:3] == "NYC":
        print(acc)

print("\nAccounts in branch 10:")
for acc in accounts:
    if acc[3:5] == "10":
        print(acc)
