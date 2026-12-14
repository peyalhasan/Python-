

def bill_input():

    name = input('Enter Customer name: ').strip().title()
    meter_number = input("Enter your Metter number: ").strip()
    while True:
        try:
            prev_reading = float(input("Enter your previous reading: "))
            current_reading = float(input("Enter your current reading: "))

            if(prev_reading and current_reading >=0 and current_reading > prev_reading ):
                break
            else:
                print("Enter a vlaid input!")
        except:
            print("Enter positive number only!")

    Name = 'Name'
    MeterNumber = 'Meter Number'
    PreviousReading = 'Previous Reading'
    CurrentReading = 'Current Reading'

    info = {
        Name:name,
        MeterNumber: meter_number,
        PreviousReading: prev_reading,
        CurrentReading: current_reading
    }

    return info


def unit(current:int, previous:int):
    unit_consumed = current - previous
    return unit_consumed

def energy_charge(unit):
    charge = 0
    unit = unit
    print(unit)

    if(unit <= 100):
        charge += unit * 5
    elif(unit <= 200):
        charge = (100 * 5) + ((unit - 100) * 7)
    elif(unit > 200):
        charge = (100 * 5) + (100 * 7) + ((unit - 200) * 10)

    return charge


def bill(charge):
    vat = charge * 0.05
    total_bill = charge + vat

    return total_bill

