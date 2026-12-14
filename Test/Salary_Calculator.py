from reuseable import gross_salary, Tax, user_info 


employes = []

recordedEmployes = []

while True:
    operation = input("Add employe? a. View All Reocrd? v. Exit? x :").lower()

    if(operation == 'a'):
        # Cllect User information and stored 
        information = user_info()
        employes.append(information)

        for em in employes:
         for x in em:
            if x == 'Name': name = em[x]
            if x == 'ID': id = em[x]
            
            if(x == 'Basic_Salary'):
                salary = em[x]
                
                if(em[x] > 0):

                    Name = 'Name'
                    Id = 'ID'
                    Gross_Salary = 'Gross Salary' 
                    Taxs = 'Tax'
                    Net_Salary = 'Net Salary'
                  
                    grossSalary = gross_salary(salary)
                    tax = Tax(grossSalary)
                    netSalary = grossSalary - tax

                    record = {
                        Name: name,
                        Id: id,
                        Gross_Salary: grossSalary,
                        Taxs: tax,
                        Net_Salary: netSalary
                    }
                    recordedEmployes.append(record)


                else:
                    print("Salary should be a negative number")
        continue
    elif(operation == 'v'):
       print('Total Employes record',recordedEmployes)
    elif(operation == 'x'):
       break
       

a = len(recordedEmployes)
print('Total Employes record',recordedEmployes)
print('Length of record',a)


