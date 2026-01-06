#decie grade for pass/fail
score=int(input("what is the score"))
name=input("enter the student name:")
if score >= 90:
    grade="A"
    result ="pass"
elif score >=80:
    grade="B"
    result ="pass"
elif score >=70:
    grade="C"
    result ="pass"
elif score >=60:
    grade="D"
    result="pass"
elif score >=50:
    grade="E"
    result="pass"
else:
    grade = "F"
    result ="fail"

#display result
print("\nstudent Name:", name)
print("score:", score)
print("grade:", grade)
print("result:", result)





#excercise 2
year =int(input("enter a year:"))

if (year % 4==0 and year % 100 !=0)or(year % 400==0):
    print(year,"is a leap year")
else:
    print (year, "is not a leap year")





    #excercie 3
salary=float(input("enter your salary:"))

if salary <= 1000:
    tax = salary *0.20
elif salary <= 2500:
    tax = salary *0.15
else:
    tax = salar * 0.10
remaining_salary = salary - tax
print(f"your salary is {salary}, of which {tax} is tax and you take home {remaining_salary}")



#excercise 4
num1= int(input("enter  first nmber:"))
num2=int(input("enter second number:"))
num3=int(input("enter third number:"))
largest = num1
if num2 > largest:
