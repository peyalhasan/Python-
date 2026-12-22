import os

BLISE_FILE = os.path.join(os.path.dirname(__file__),'bills.txt')

def text_input(prompt):
    while True:
        try:
            value = input(prompt).strip()
            if value:
                return value
            else: 
                print("Input cannot be empty. Please try again.")
        except Exception as e:
            print(f"An error occurred: {e}. Please try again.")


def number_input(prompt):
    while True: 
        value = input(prompt).strip()
        if value:
            value = float(value)
            if value >= 0:
                return value
            else:
                print("Please enter a non-negative number.")
        else:
            print("Invalid input. Please enter a valid number.")

def yes_no_input(prompt):

    while True: 

        response = input(prompt).strip().lower()
        if response in ['y', 'n']:
            return response == 'y'
        else:
            print("Invalid input. Please enter 'y' or 'n'.")

def discount(total):
    if total >= 5000:
        return total * 0.10
    elif total >= 2000 and total < 5000:
        return total * 0.05
    else:
        return 0



def save_bill(customer_name,net_payable,products,discount, total):
    with open(BLISE_FILE, 'a') as file:
        file.write("\n========== SHOPPING BILL ==========\n")
        file.write(f"Customer Name: {customer_name}\n")

        for product in products:
            subtotal = product["quantity"] * product["unit"]

            file.write(f"\nProduct Name: {product['product_name']}\n")
            file.write(f"Quantity: {product['quantity']}\n")
            file.write(f"Unit Price: {product['unit']:.2f}\n")
            file.write(f"Product Price: {subtotal:.2f}\n")
        file.write(f"\nTotal Amount: {total:.2f}\n")
        file.write(f"Discount: {discount:.2f}\n")
        file.write(f"Net Payable Amount: {net_payable:.2f}\n")
        file.write("===================================\n")


def view_bill():
    try:
        if os.path.exists(BLISE_FILE):
            with open(BLISE_FILE, 'r') as file:
                content = file.read()
                print(content)
        else:
            print("No bill records found.")
    except Exception as e:
        print(f"An error occurred while reading the bill: {e}")
    


def add_bill():
    products = []

    customer_name = text_input("Enter your name: ")

    while True:
        product_name = text_input("Enter the product name: ")
        quantity = number_input("Enter the quantity: ")
        unit = number_input("Enter the price per unit: ")

        product = {
            "product_name": product_name,
            "quantity": quantity,
            "unit": unit
        }

        products.append(product)

        if not yes_no_input("Do you want to add another product? (y/n): "):
            break

    total = 0
    for product in products:
        subtotal = product["quantity"] * product["unit"]
        total += subtotal
        print(f"Subtotal for {product['product_name']}: {subtotal}")

    discount_amount = discount(total)
    net_payable = total - discount_amount

    save_bill(customer_name, net_payable, products,discount_amount, total)

    print(f"\n Bill saved successfully!")


def main():
    while True: 
        print("\n--- Billing System ---")
        print("1. Add Bill")
        print("2. View Bill")
        print("3. Exit")

        choice = input("Enter your choice (1/2/3): ").strip()

        if choice == '1':
            add_bill()
        elif choice == '2':
            view_bill()
        elif choice == '3':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()

