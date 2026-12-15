#this is my first ever personal python project
first_name = "Michael"
last_name = "Ferrari"
full_name = first_name + " " + last_name
address = "325 ST. Paul Street, Houston"
address += ',Apartment 5E'
employee_age = 29
employee_info = full_name + ' is ' + str(employee_age) + ' years old'
print(employee_info)
experience_years = 6
experience_info = 'Experience: ' + str(experience_years) + ' years'
print(experience_info)
position = "Data Engineer"
salary = "$15,000"
employee_card = f'Employee: {full_name} | Age: {employee_age} | Position: {position} | Salary: {salary}'
print(employee_card)
employee_code = "DEV-2026-MF-001"
department = employee_code[0:3]
print(department)
year_code = employee_code[4:8]
print(year_code)
initials = employee_code[9:11]
print(initials)
