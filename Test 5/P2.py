n = int(input("Enter the original number of coins : "))
coins = list(map(int, input("Enter the coins separated by space : ").split()))

for i in coins:
    if coins.count(i) % 2 != 0:
        print(i)
        break
