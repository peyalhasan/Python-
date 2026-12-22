
# n = int(input("Enter number: "))
n=3

# for i in range(n+1):
#     print('*'*i)

n = 6  
for i in range(1, n + 1):
    print(" " * (n - i) + "*" * (2 * i - 1))