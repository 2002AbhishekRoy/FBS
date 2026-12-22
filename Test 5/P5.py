a = []
b = []

alen = int(input("Enter the max limit for the first list : "))

for i in range(alen):
    num1 = int(input(f"Enter the value {i + 1} : "))
    a.append(num1)


blen = int(input("\nEnter the max limit for the second list : "))

for i in range(blen):
    num2 = int(input(f"Enter the value {i + 1} : "))
    b.append(num2)


uni = list(set(a).union(set(b)))

print("Union of two list : ")
print(uni)
