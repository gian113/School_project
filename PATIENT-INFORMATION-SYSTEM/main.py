import os
os.system("clear")

'''
aira - creating the loop and helping with functions
xian - admin and user mode with a password system, also helped with process options
gian - creating most functions and debugging
'''


# Prince
import functions # this is in a separate file


# Xian
while True: 

    os.system("clear") # clears the terminal
    print("===== PATIENT INFORMATION SYSTEM =====")
    print("KINDLY CHOOSE TO PROCEED")
    print("[1]ADMIN\n[2]USERMODE")

    position = ""
    try:
        choose = int(input("Kindly type the number chosen: ")) # inputs value and if it is not a value, it will display 
    except ValueError:
        
        os.system("clear")
        input("Input an interger or whole number please.\nPRESS ENTER...") # must press enter to return to menu
        continue

    admin = 1
    usermode = 2

    while choose == admin:

        os.system("clear")
        print("=== ADMIN ===") 

        password = input("Enter Password:")
        if password =="adminroot123":
            
            print("Login Successful!")
            print("Welcome Admin!~\n")

            try:
                match int(input("[1] Clinical Information System\n[2] Clinical Support System\n[3] Exit\nChoose to proceed:")):
                    case 1:

                        functions.clocked()
                        input("press enter to exit")
                        break

                    case 2:

                        functions.clinical_resources()
                        input("press enter to exit")
                        break

                    case 3:

                        break

                    case _:

                        break

            except ValueError:
                input("Input an integer or whole number please.\nPRESS ENTER...")
                continue
        
                
        else:
            print("INVALID PASSWORD!")
            break

    while choose == usermode:

        os.system("clear")
        print("==== PATIENT INFORMATION SYSTEM ====")
        print("[1] Patient Registration Application\n[2] Resources & Services Management Application\n[3] Billing Services\n[4] Exit")
# Aira

        
        # add billing option > payment method > patient name & I.D. = total balance, payed.
        try:

            system = int(input("Choose to proceed: \n"))
            registration_system = 1
            resources_services = 2
            Billing = 3

        except ValueError:
            os.system("clear")
            input("Input an integer or whole number please.\nPRESS ENTER...")
            continue

        if system == 4:
            break
        
        while system == registration_system:
            os.system("clear")
            

            print("=== Registration Application ===")
            print("[1] Patient Registration\n[2] Guest Registration\n[3] Exit")

            patient_registration = 1
            guest_registration = 2


            try:
                registration = int(input("Choose to proceed: \n"))
            except ValueError:
                input("Input an integer or whole number please.\nPRESS ENTER...")
                continue
            if registration == patient_registration:
                
                functions.patient_reg()
                print("successfully registered as patient")
                break

            elif registration == guest_registration:

                functions.guest_reg()
                break

            elif registration == 3:
                break

        while system == resources_services:
            os.system("clear")
            print("=== Resources & Services Management ===")
            print("[1] Schedule an Appointment\n[2] Search for Patient\n[3] Exit")
            try:
                schedule_appointment = 1
                patient_search = 2

                management = int(input("Choose to proceed: \n"))
            except ValueError:
                input("Input an integer or whole number please.\nPRESS ENTER...")
                continue
            while management == schedule_appointment:

                functions.appointment()
                break

            while management == patient_search:

                functions.search()
                break

            if management == 3:
                break

        while system == Billing:

            os.system("clear")
            print("=== Billing ===\n")
            functions.billing()
            break
