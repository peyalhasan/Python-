file = open('class 13/abc/abc/xyz/report.txt', 'a')

choise = 'y'

while True: 
    if choise == 'y':
        name = input("Enter your texts: ")
        file.write('\n' + name)
        
    choise = input("Do you want to write anything more y/n ? ").strip()

    if(choise == 'n'):
        file.close()
        break
    elif choise == 'y':
        continue
    else:
        print("Please enter y or n")


