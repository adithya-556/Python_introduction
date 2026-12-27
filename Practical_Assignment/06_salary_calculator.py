# salary calculation of an employee
name = input("Enter employee name:")
employee_id = input("Enter employee id:")
department = input("Enter employee department:")
basic_salary = float(input("Enter the basic salary:"))


# calculations
hra = basic_salary * 0.20
da = basic_salary * 0.10
pf = basic_salary * 0.12

gross_salary = basic_salary + hra + da
tax = gross_salary * 0.05
net_salary = gross_salary - pf - tax
annual_salary = net_salary *12

print("="*50)
print("salary calculator".center(40))
print("="*50)
print(f"Employee name : {name}")
print(f"Employee ID : {employee_id}")
print(f"Department  : {department}")
print(f"Basic salary : Rs. {basic_salary}")
print(f"HRA      : Rs. {hra}")
print(f"DA       : Rs. {da}")
print(f"Gross Salary : Rs. {gross_salary}")
print(f"PF Deduction : Rs. {pf}")
print(f"Tax Deduction : Rs. {pf}")
print(f"Net salary   : Rs. {net_salary}")
print(f"Annual salary : Rs. {annual_salary}")
print("="*50)