# Program to calculate the sum of numbers from 1 to N

n = int(input("Enter a positive integer N: "))

if n < 1:
    print("Please enter a positive integer greater than or equal to 1.")
else:
    total = 0
    for i in range(1, n + 1):
        total = total + i
    print("The sum of numbers from 1 to", n, "is:", total)

