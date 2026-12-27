# it is the first assignment to display the personal information
name =input("enter your full name: ") # user enters the name
age = int(input("enter your age:"))# user enters the age of him
city = input("enter your city: ")# user enters the city
qualification = input("Enter your qualification: ")# user enters the qualification
cgpa = float(input("Enter your CGPA: "))# user enters the cgpa
goal = input("Enter your career goal: ")# user enters the his goal
print(f"=============================")
print(f"\t PERSONAL PROFILE")
print(f"==============================")
print(f"NAME : {name}")
print(f"AGE  : {age}")
print(f"CITY : {city}")
print(f"QUALIFICATION : {qualification}")
print(f"CGPA : {cgpa:.2f}")
print(f"CAREER GOAL : {goal}")
print(f"==============================")