import os

BLISE_FILE= os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bills.txt')


'''Taxt input'''

def text_input(prompt):
    while True:
        try:
            value = input(prompt).strip().title()
            return value
        except:
            print("Input will be text only")

'''Number Input'''

def number_input(prompt):
    while True:
        try:
            value = round(float(input(prompt)))
            if value < 0:
                print('Please input positive number.')
                continue
            return value
        except:
            print('Input will be number only!')


'''unit calculate'''

def charge_cal(unit):
    charge = 0
    try:
        if unit > 0:

            if(unit >= 100):
                charge = 100 * 5
                unit = unit - 100
            else:
                charge += unit * 5
                unit = 0
            if(unit > 100 and unit <= 200):
                charge += 100 * 7
                unit = unit - 100
            else:
                charge += unit * 7
                unit = 0

            if(unit > 200):
                charge += unit * 10
                unit = 0
            else:
                charge += unit * 10
                unit = 0
          
    except ValueError as e:
         print(e,"Unit will be positive number!")
    return charge


'''Vat calculate'''

def vat_cal(charge):

    try:
        if(charge>0):
            vat = charge * 0.05
    except KeyError as e:
        print(e)

    return round(vat)

'''save bill'''

def save_bill(name, meter_number, unit, total):
    with open(BLISE_FILE,'a') as f:
        f.write('=======Electricity bill=========\n\n')
        f.write(f'Customer name: {name} \n')
        f.write(f'Meter number: {meter_number}\n')
        f.write(f'Total units: {unit}\n')
        f.write(f'Total bill: {total}\n\n')

'''View all bill'''
def view_bills():
    with open(BLISE_FILE,'r') as f:
        print("========All Customer Electricity bills========\n\n")
        print(f.read())


view_bills()

'''Add bill'''

def add_bill():
    name = text_input('Enter customer name: ')
    
    while True:
        if not name:
            name = text_input('Name could not be empty: ')
        else:
            break

    meter_number = text_input('Enter meter number: ')

    while True:
        if not meter_number: 
            meter_number = text_input('Meter number should not be empty: ')
        else:
            break

    prevreading = number_input('Enter previous reading: ')
    currentreading = number_input('Enter current reading: ')
    
    while True:
            if (prevreading > currentreading):
                currentreading = number_input("Current reading will be more than previous!: ")
                continue
            else:
                break
    
    unit = currentreading - prevreading
    charge = charge_cal(unit)
    vat = vat_cal(charge)
    total = round(charge + vat)

   
    try:
        save_bill(name, meter_number, unit, total)
        print("Bill saved Successfully\n")
    except ValueError as e:
        print(e)


'''Delete bill'''

def delete_last_bill():
    header = '=======Electricity bill========='

    if not os.path.exists(BLISE_FILE):
        print('No bill found')
        return

    with open(BLISE_FILE, 'r') as f:
        content = f.read()

    start = content.rfind(header)

    if start == -1:
        print('No bills to delete.')
        return 

    with open(BLISE_FILE, 'w') as f:
        f.write(content[:start])

    print('Last bill removed.')


'''Main function'''
def main():
    while True:
        print('\n\nElectricity bill calculator')
        print('1. Type 1 for add: ')
        print('2. Type 2 for remove last bill: ')
        print('3. Type 3 for view all: ')
        print('4. Type 4 for exit: ')

        n = input('\nX. Enter your input: ')

        if(n == '1'):
            add_bill()
        elif(n == '2'):
            delete_last_bill()
        elif(n == '3'):
            view_bills()
        elif(n=='4'):
            print("\nThanks you!")
            break


main()
