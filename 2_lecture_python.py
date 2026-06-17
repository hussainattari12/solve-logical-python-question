# salery = float(input("Enter the monthly salary: "))

# if salery < 500000:
#     salery_deduct = salery - 0
#     print(f"salary after deduction tax: {salery_deduct}")
# elif salery > 500000 and salery < 1000000:
#     salery_deduct = salery - (salery/10)
#     print(f"salary after deduction tax: {salery_deduct}")
# elif salery > 1000000 and salery < 2000000:
#     salery_deduct = salery - (salery/20)
#     print(f"salary after deduction tax: {salery_deduct}")
# elif salery > 2000000:
#     salery_deduct = salery - (salery/30)
#     print(f"salary after deduction tax: {salery_deduct}")

# print("**********************************************************")

# ctc = float(input("Enter CTC (in Lakhs): "))

# # Deductions
# hra = ctc * 0.10
# da = ctc * 0.05
# pf = ctc * 0.03

# # Tax calculation
# if ctc < 5:
#     tax = 0
# elif ctc <= 10:
#     tax = ctc * 0.10
# elif ctc <= 20:
#     tax = ctc * 0.20
# else:
#     tax = ctc * 0.30

# # Annual salary after deductions
# annual_salary = ctc - hra - da - pf - tax

# # Monthly in-hand salary
# monthly_salary = annual_salary / 12

# print("Monthly In-Hand Salary =", round(monthly_salary, 2), "Lakhs")

# print("**********************************************************")

# n = int(input("enter the nth term: "))

# a = 0
# b = 1
# i = 0
# while i < n:
#     print(a)
#     c = a + b
#     a = b
#     b = c
#     i += 1

# print("**********************************************************")

# n = int(input("enter the factorial nth term: "))

# fact = 1
# i = 1
# while i <= n:
#     fact = fact * i
#     i += 1

# print(fact)

# print("**********************************************************")

# n = int(input("enter the  nth term: "))
# sum = 0
# for i in range(1,n + 1):
#     if i%5 == 0:
#         continue
    
#     sum += i

#     if sum > 300:
#         break

# print(sum)

# print("**********************************************************")


# n = int(input("Enter N: "))

# total = 0

# for i in range(1, n + 1):

#     # Skip numbers divisible by 5
#     if i % 5 == 0:
#         continue

#     total += i

#     # Stop if sum becomes greater than 300
#     if total > 300:
#         break

# print("Final Sum =", total)

# print("**********************************************************")
# sum = 0
# count = 0
# while True:
#     n = int(input("Enter Number: "))
#     sum = sum + n
#     if n == 0:
#         break
#     count += 1

# print(sum)
# print(count)
# print(f"Average:{sum/count}")

# print("**********************************************************")

# for i in range(2000,3200+1):
#     if i%7 == 0 and i%5 != 0:
#         print(i)

# print("**********************************************************")

# for i in range(1000, 3001):
#     if i % 2 == 0:
#         print(i, end=",")
#     else:
#         continue

# print("**********************************************************")
