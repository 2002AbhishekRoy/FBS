D = [2000, 500, 200, 100, 50, 20, 10, 5]

amount = int(input("Enter the amount : "))
total_notes = 0

for i in D:
    count = amount // i          
    if count > 0:
        print(f"{i} : {count}")
        total_notes += count
        amount = amount % i      

print("Total minimum notes :", total_notes)

if amount > 0:
    print("Remaining amount (cannot be formed with given notes) :", amount)
