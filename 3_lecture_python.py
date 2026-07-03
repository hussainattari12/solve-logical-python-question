for i in range(5, 0,-1):
    for j in range(i,0,-1):
        print(j, end="")
    print()

print("*************************************************")

for i in range(1,5+1):
    for j in range(1,i+1):
        print("*", end=" ")
    print()
for i in range(4,0,-1):
    for k in range(i,0,-1):
        print("*", end=" ")
    print()

print("*************************************************")

for i in range(1, 3+1):
    print(" " * (3 - i), end="")
    print("*" * (2 * i - 1))

print("*************************************************")

for i in range(1,5+1):
    for j in range(i,0,-1):
        print(j, end="")
    print()

print("*************************************************")

n = int(input("Enter the nth term: "))
x = int(input("Enter the  x value: "))
sum = 0
for i in range(1, n+1):
    sum += ((x**i)/i)

print(sum)

print("*************************************************")

x = float(input("Enter value of x: "))
sum_series = 0

for n in range(1, 8):
    term = (1 / n) * ((x - 1) / x) ** n
    sum_series += term

print("Sum of first 7 terms =", sum_series)

print("*************************************************")

n = int(input("Enter the nth term: "))
x = int(input("Enter the  x value: "))
sum = 0
for i in range(1,n+1):
    for j in range(i,0,-1):
        sum += x

print(sum)

print("*************************************************")

n = int(input())

term = 0
sum_series = 0

for i in range(1, n + 1):
    term = term * 10 + 2
    sum_series += term

    print(term, end="")
    if i != n:
        print("+", end="")

print()
print("Sum of above series is:", sum_series)

print("*************************************************")

for i in range(1, 5):
    for j in range(1, 5):
        for k in range(1, 5):
            for l in range(1, 5):
                print(i,j,k,l)
                # if i != j and i != k and i != l and \
                #    j != k and j != l and \
                #    k != l:
                #     print(i, j, k, l, sep="")

print("*************************************************")
num = int(input("Enter a decimal number: "))

binary = ""

while num > 0:
    remainder = num % 2
    binary += str(remainder)
    num = num // 2

print("Binary equivalent is:", binary)

print("*************************************************")

num = int(input("Enter a decimal number: "))
print("Binary equivalent is:", bin(num)[2:])

print("*************************************************")
list_1 = ["husssain", "raza", "bilal", "racecar"]

for i in list_1:
    string = i
    reverse_str = string[::-1]
    # print(reverse_str)
    if string == reverse_str:
        print("palindrom")
    else:
        print("not palindrom")

print("*************************************************")

name = "hussain"
not_duplicate_str = ''
for i in name:
    if i not in not_duplicate_str:
        not_duplicate_str += i

print(not_duplicate_str)


string = "We can learn data science through campusx mentorship program."

for i in string.split():
    print(i)
    if i == "campusx":
        print(i)
