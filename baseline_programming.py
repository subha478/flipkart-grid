# Baseline Programming and Logic Assessment

# 1. Check whether a number is Even or Odd
number = 17

if number % 2 == 0:
    print("1. Even")
else:
    print("1. Odd")


# 2. Check whether a student Passed or Failed
marks = 75

if marks >= 40:
    print("2. Pass")
else:
    print("2. Fail")


# 3. Find the Largest of Two Numbers
num1 = 25
num2 = 40

if num1 > num2:
    print("3. Largest number:", num1)
else:
    print("3. Largest number:", num2)


# 4. Calculate the Sum of First 10 Natural Numbers
total = 0

for i in range(1, 11):
    total = total + i

print("4. Sum of first 10 natural numbers:", total)


# 5. Print Numbers from 1 to 10
print("5. Numbers from 1 to 10:")

for i in range(1, 11):
    print("       ",i)
