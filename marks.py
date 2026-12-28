# Program to calculate total marks and percentage for five subjects

sub1 = float(input("Enter marks for Subject 1 (out of 100): "))
sub2 = float(input("Enter marks for Subject 2 (out of 100): "))
sub3 = float(input("Enter marks for Subject 3 (out of 100): "))
sub4 = float(input("Enter marks for Subject 4 (out of 100): "))
sub5 = float(input("Enter marks for Subject 5 (out of 100): "))

total = sub1 + sub2 + sub3 + sub4 + sub5
percentage = (total / 500) * 100

print("Total Marks:", total, "/ 500")
print("Percentage:", round(percentage, 2), "%")

