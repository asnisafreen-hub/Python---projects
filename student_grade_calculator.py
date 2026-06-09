name = input("Enter your name: ")

maths = int(input("Enter maths mark: "))
science = int(input("Enter science mark: "))
English = int(input("Enter english mark: "))


total = maths + science+ English
average = total / 3


if average >= 90:
     grade = "A"
elif average >= 75:
     grade = "B"
elif average >= 50:
     grade = "C"
else:
     grade = "D"

result = "Pass!" if average >=40 else "Fail"

print("-------------------")
print("Student: ",  name)
print(f"Average: {average:.2f}")
print("Grade: ",  grade)
print("Result: ",  result)
print("-------------------")
