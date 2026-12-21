import csv
import math
import os


BILL_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bills.txt')


'''Read Number input'''

def read_reading(data):
    while True:
        try:
            value = float(input(data))
        except ValueError:
            print("Enter a number only!")
            continue

        if not math.isfinite(value) or value < 0:
            print("Enter a finite, non-negative number!")
            continue
        return value


'''Take input'''
def bill_input():

    name = input('Enter Customer name: ').strip().title()
    meter_number = input("Enter your Meter number: ").strip()

    while not name:
        name = input('Name cannot be empty: ').strip().title()
    while not meter_number:
        meter_number = input('Meter number cannot be empty: ').strip()


    while True:
            prev = read_reading("Enter your previous reading: ")
            curr = read_reading("Enter your current reading: ")

            if(curr > prev):
                break
            print('Current reading must be greater than previous reading!')

    Name = 'Name'
    MeterNumber = 'Meter Number'
    PreviousReading = 'Previous Reading'
    CurrentReading = 'Current Reading'

    info = {
        Name:name,
        MeterNumber: meter_number,
        PreviousReading: prev,
        CurrentReading: curr
    }

    return info


''''''
def unit(current:float, previous:float):
    unit_consumed = current - previous

    if unit_consumed < 0:
        raise ValueError("Current reading is lower than previous reading")

    return unit_consumed


'''Total Charge'''
def energy_charge(unit:float):

    tier1 = min(unit, 100) * 5
    tier2 = max(min(unit,200) - 100, 0) * 7
    tier3 = max(unit - 200, 0) * 10

    return tier1 + tier2 + tier3

'''Total bill '''
def bill(charge, vat_rate = 0.05):
    
    total_bill = round(charge * (1 + vat_rate), 2)

    return total_bill


'''Handle File'''

def save_bill(name, metter_number, units, total):
    try:
        with open(BILL_FILE, 'a', newline="", encoding='utf-8') as f:
            csv.writer(f).writerow([name, metter_number,f"{units:.2f}", f"{total:.2f}" ])
            return True
    except OSError as e:
        print(f'Error: could not save the bill({e}).')


def load_bills():
    if not os.path.isfile(BILL_FILE):
        return []
    
    bills = []
    try:
        with open(BILL_FILE, newline='', encoding='utf-8') as f:  
            for row in csv.reader(f):
                if len(row) == 4:
                    try:
                        float(row[2]); float(row[3])
                    except ValueError:
                        continue
                    bills.append(row)
    except OSError as e:
        print(f"Error could not read the bill file({e})")

    return bills


def add_customer_bill():
    print("\n --- Add Customer Bill ---")

    info = bill_input()
    name = info['Name']
    metter_number = info['Meter Number']
    previous = info['Previous Reading']
    current = info['Current Reading']

    units = unit(current, previous)
    energyCharge = energy_charge(units)
    totalBill = bill(energyCharge)

    print("\n------ Bill Summary ------")
    print(f"Customer Name   : {name}")
    print(f"Meter Number    : {metter_number}")
    print(f"Units Consumed  : {units:.2f}")
    print(f"Energy Charge   : {energyCharge:.2f} Tk")
    print(f"Total Bill      : {totalBill:.2f} Tk")
    print("--------------------------")

    if save_bill(name,metter_number,units, totalBill):
        print("Success: bill saved to bills.txt")


def view_all_bills():
    print("\n--- All Saved Bills ---")
    bills = load_bills()
    if not bills:
        print("No bills found. Add a customer bill first.")
        return
    print(f"{'No.':<5}{'Customer Name':<22}{'Meter Number':<16}{'Units':>10}{'Total Bill':>14}")
    print("-" * 67)
    for i, (name, meter, units, total) in enumerate(bills, start=1):
        print(f"{i:<5}{name:<22}{meter:<16}{float(units):>10.2f}{float(total):>14.2f}")
    print("-" * 67)
    print(f"Total bills: {len(bills)}")

def main():
    while True:
        print("\n===== Electricity Bill Calculator =====")
        print("1. Add Customer Bill")
        print("2. View All Bills")
        print("3. Exit")
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            add_customer_bill()
        elif choice == "2":
            view_all_bills()
        elif choice == "3":
            print("Thank you for using the Electricity Bill Calculator. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2 or 3.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram stopped. Goodbye!")