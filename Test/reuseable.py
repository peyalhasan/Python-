# Function take user input
def user_info():
    name = input("Please enter your Name: ").strip().title()
    id = input('Please enter your ID: ').strip()
    designation = input('Please enter your Designation: ').strip()
    while True:
        try:
            basic_salary = float(input('Please enter your Basic salary: '))
            break
        except:
            print('Salary will be a number')


    Name = 'Name'
    Id = 'ID'
    Designation = 'Designation'
    Basic_salary = "Basic_Salary"
    
    employe = {
            Name: name,
            Id: id,
            Designation: designation,
            Basic_salary: basic_salary
    }
    
    return employe

# Function calculate Gross salary

def gross_salary(salary:int):
    houseRent = salary * 0.4
    medical = salary * 0.1
    grossSalary = salary + houseRent + medical

    return grossSalary


# Tax Calculation 

def Tax(grossSalary:int):
    tax = 0

    if(grossSalary >= 50000):
        tax = grossSalary * 0.1
    elif(grossSalary >= 30000 and grossSalary <= 49999):
        tax = grossSalary * 0.05
    else:
        tax = 0

    return tax