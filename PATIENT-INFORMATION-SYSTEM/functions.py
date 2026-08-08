import os, random, json

def patient_reg():
    while True:
        os.system("clear")
        registered_fname = input("\n== Input First Name ==\n")
        registered_lname = input("\n== Input Last Name ==\n")
        registered_sex = input("\n== Input Sex of Patient == \n")
    

        if registered_sex.capitalize() not in ["Male", "Female"]:

            os.system("clear")
            input("Please input correct SEX.\n\nPRESS ENTER TO RESTART REGISTRATION")
            continue
        
    
        try:
            registered_age = int(input("\n== Input Age of Patient ==\n"))
        except ValueError:
            input("Must be a number/integer.\n\nPRESS ENTER TO RESTART REGISTRATION")
            continue
        registered_blood = input("\n== Input Blood of Patient == \n(ex: O-, O)")
        blood_types = ["B", "A", "AB", "O", "B-", "A-", "AB-", "O-"]
        if registered_blood.strip().upper() not in blood_types:
            input("Wrong Blood-type. (PLEASE PRESS ENTER TO RESTART PATIENT REGISTRATION.)")
            continue

        patient_id = registered_fname + registered_lname

        register = {
            "Name": f"{registered_fname.capitalize()} {registered_lname.capitalize()}",
            "Sex": registered_sex.capitalize(),
            "Age": registered_age,
            "Blood Type": registered_blood,
            "I.D.": len(patient_id) + 1 + random.randint(100000, 999999),
            "Room Number": random.randint(10, 30)
        }

        data_list = []

        if os.path.exists('database/Patient_data.json') and os.path.getsize('database/Patient_data.json') > 0:

            with open('database/Patient_data.json', 'r', encoding="utf-8") as file:
                data_list = json.load(file)

        patient_exists = False

        for i, is_exist in enumerate(data_list):

            if is_exist["Name"] == register["Name"]:

                data_list[i] = register
                patient_exists = True
                print(f"overwritten patient data {register['Name']} successfully")
                break

        if not patient_exists:
                
                data_list.append(register)
                print(f"New patient {register['Name']} has been registered.")
                
        with open('database/Patient_data.json', 'w') as file:
            json.dump(data_list, file, indent=4)
        break

# Guest Registration

def guest_reg():
    os.system("clear")
    registered_fname = input("\n== Input First Name ==\n")
    registered_lname = input("\n== Input Last Name ==\n")
    Guest_id = registered_fname + registered_lname

    register = {
        "Name": f"{registered_fname.capitalize()} {registered_lname.capitalize()}",
        "I.D.": len(Guest_id) + 1,
    }

    data_list = []

    if os.path.exists('database/guest_data.json') and os.path.getsize('guest_data.json') > 0:

        with open('database/guest_data.json', 'r', encoding="utf-8") as file:
            data_list = json.load(file)

    data_list.append(register)

    with open('database/guest_data.json', 'w') as file:
        json.dump(data_list, file, indent=4)

# Appointment 

def appointment():
    os.system("clear")
    registered_fname = input("\n== Input First Name ==\n")
    registered_lname = input("\n== Input Last Name ==\n")
    try:
        registered_age = int(input("\n== Input Age of Patient ==\n"))
    except ValueError:
        input("Input an integer or whole number please.\nPRESS ENTER...")
    try:
        registered_phone = int(input("\n== Input Phone Number ==\n"))
    except ValueError:
        input("Input an integer or whole number please.\nPRESS ENTER...")
    patient_id = registered_fname + registered_lname

    register = {
        "Name": f"{registered_fname.capitalize()} {registered_lname.capitalize()}",
        "Age": registered_age,
        "I.D.": len(patient_id),
        "Phone Number": registered_phone
    }

    data_list = []

    if os.path.exists('database/appointments.json') and os.path.getsize('appointments.json') > 0:

        with open('database/appointments.json', 'r', encoding="utf-8") as file:
            data_list = json.load(file)

    data_list.append(register)

    with open('database/appointments.json', 'w') as file:
        json.dump(data_list, file, indent=4)

# Search for Patient

def search():
    os.system("clear")
    query = input("\n== Type Patient Name to Search ==\n").strip().lower()
    
    if not os.path.exists('database/Patient_data.json') or os.path.getsize('database/Patient_data.json') == 0:
        print("\nNo patient records found.\n")
        return

    with open('database/Patient_data.json', 'r', encoding="utf-8") as file:
        patients = json.load(file)
    
    found = False
    if isinstance(patients, list):
        for patient in patients:
            if query in patient["Name"].lower():
                print("\n--- Patient Found ---")
                print(f"Name: {patient['Name']}")
                print(f"I.D.: {patient['I.D.']}")
                print(f"Age: {patient['Age']}")
                print(f"Sex: {patient['Sex']}")
                print(f"Blood Type: {patient['Blood Type']}")
                print(f"Room Number: {patient['Room Number']}\n")
                input(f"PLEASE PRESS ENTER TO RETURN TO MENU...")
                found = True
        
        if not found:
            input("No matching patient found.\nPLEASE PRESS ENTER TO RETURN TO MAIN MENU")

# Checks if items are on stock and which doctors are available today

def clocked():
    os.system("clear")
    working = "Clocked in"
    with open('database/Medical_personel.json', 'r') as file:
        doctors = json.load(file)
    if isinstance(doctors, list):
        for doctor in doctors:
            if working in doctor["Status"]:
                print("Doctors working today:")
                print(f"\n{doctor["Name"]}\n")

def clinical_resources():
    os.system("clear")
    stock = "On stock"
    with open('database/Equipment.json', 'r') as file:
        resources = json.load(file)
    if isinstance(resources, list):
        for resource in resources:
            if stock in resource["Status"]:
                print("Equipment (ONLY ON STOCK):")
                print(f"{resource["Name"]}")

# Billing processses and such
def get_valid_input(prompt, validation_fn, error_msg):
    while True:
        val = input(prompt).strip()
        if validation_fn(val):
            confirm = input(f"Is this correct: '{val}'? (Y/n): ").strip().lower()
            if confirm != 'n':
                return val
        else:
            print(error_msg)

def generate_receipt():
    total = random.randrange(1000, 20000)
    receipt_no = random.randint(1000000000000, 9999999999999)
    print(f"\n--- RECEIPT ---")
    print(f"Total Amount for Patient: ${total}")
    print(f"Receipt No.: {receipt_no}")
    print("Please present this receipt number to the counter after printing.\n")

def billing():
    # Ensure database file exists cus i might've deleted it
    db_path = 'database/Patient_data.json'
    if not os.path.exists(db_path):
        print(f"Error: Could not find database file at '{db_path}'.")
        return

    with open(db_path, 'r', encoding="utf-8") as file:
        patients = json.load(file)

    while True:
        os.system("clear")
        patient_id = input("Please input patient ID (or type 'exit' to quit):\n").strip()
        if patient_id.lower() == 'exit':
            break

        # Check if patient exists;-;
        found = False
        if isinstance(patients, list):
            for patient in patients:
                if str(patient["I.D."]) == patient_id.strip():
                    found = True
                    break

        if not found:
            print("No matching patient found.\n")
            continue

        # Displays them total
        os.system("clear")
        generate_receipt()

        # Selects them payments and such
        print("Input mode of payment:\n1. Cash\n2. Card\n3. Bank Transfer")
        mode = input("Select choice (1-3): ").strip()

        if mode == '1':
            print("Payment recorded as Cash.")
        elif mode == '2':
            cc_number = get_valid_input(
                prompt="Please input your credit card number (16 digits):\n",
                validation_fn=lambda x: x.isdigit() and len(x) == 16,
                error_msg="Invalid card number! Must be exactly 16 digits."
            )
            
            cvv = get_valid_input(
                prompt="Input CVV (3-4 digits):\n",
                validation_fn=lambda x: x.isdigit() and 3 <= len(x) <= 4,
                error_msg="Invalid CVV! Must be 3 or 4 digits."
            )

            expiration = get_valid_input(
                prompt="Provide expiration date (MM/YY):\n",
                validation_fn=lambda x: len(x) == 5 and x[2] == '/' and x[:2].isdigit() and x[3:].isdigit(),
                error_msg="Invalid format! Use MM/YY."
            )

            pin = input("Input PIN: ")

            print("Card payment processed successfully.")
        elif mode == '3':
            print("Please transfer to Bank Account: XXXX-XXXX-XXXX and show confirmation.")
        else:
            print("Invalid payment mode selected.")

        input("\nPress ENTER to return to main menu...")
