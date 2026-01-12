# 27. TO‘RTBURCHAK VA SHAKLLAR
n = int(input())

# to‘ldirilgan
for i in range(n):
    print("*" * n)

print()

# bo‘sh
for i in range(n):
    if i == 0 or i == n-1:
        print("*" * n)
    else:
        print("*" + " "*(n-2) + "*")

print()

# piramida
for i in range(1, n+1):
    print(" "*(n-i) + "*"*(2*i-1))
