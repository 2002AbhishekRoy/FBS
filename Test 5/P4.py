a = []
freq = {}

n = int(input("Enter the max limit : "))

for i in range(n):
    num = int(input(f"Enter the value {i + 1} : "))
    a.append(num)


for item in a:
    if item in freq:
        freq[item] += 1
        
    else:
        freq[item] = 1       

print("Element frequencies:")

for key in freq:
    print(f"{key} : {freq[key]}")
