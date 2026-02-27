Name=input("Enter your name: ")
mark1=int(input("Enter the marks for subject 1: "))
mark2=int(input("Enter the marks for subject 2: "))
mark3=int(input("Enter the marks for subject 3: "))
total=mark1+mark2+mark3
percentage=(total/300)*100
if percentage >= 75:
    grade="A"
elif percentage >= 60:
    grade="B"
elif percentage >= 40:
    grade="C"
elif percentage < 40:
    grade="D"
print(Name)
print("Total:", total, "/300")
print("Percentage:", percentage, "%")
print("Grade:", grade)