import random
import json
import os

sexes = ["Male", "Female"]

surnames = [
    "dela Cruz", "Santos", "Reyes", "Cruz", "Bautista", 
    "Del Rosario", "Gonzales", "Aquino", "Ramos", "Garcia", 
    "Lopez", "Fernandez", "Mendoza", "Flores", "Perez", 
    "Castillo", "Francisco", "Rivera", "Delos Santos", "Sanchez"
]
first_names = [
    "Nathaniel", "Jacob", "Gabriel", "Nathan", "Ezekiel", 
    "James", "Ethan", "Angelo", "Matthew", "Liam", "Althea",
    "Angel", "Samantha", "Princess", "Nathalie", "Sofia",
    "Chloe", "Zia", "Zoey", "Ayesha"
]
bloods = ["B+", "A+", "AB+", "O+", "B-", "A-", "AB-", "O-"]

medical_equipment = [

    "Stethoscope",
    "Blood Pressure Monitor",
    "Ophthalmoscope",
    "Otoscope",
    "Pulse Oximeter",
    "Thermometer",
    "Electrocardiogram (ECG) Machine",
    "Ultrasound Machine",
    "X-ray Machine",
    "CT Scanner",
    "MRI Machine",
    
    "Ventilator",
    "Defibrillator",
    "Infusion Pump",
    "Dialysis Machine",
    "Patient Monitor",
    "Oxygen Concentrator",
    "CPAP Machine",
    
    "Scalpel",
    "Surgical Scissors",
    "Forceps",
    "Suction Unit",
    "Autoclave",
    "Surgical Lights",
    "Anesthesia Machine",
    "Hospital Bed",
    "Wheelchair",
    "IV Stand"
]


new_patients = []

for _ in surnames:
    fname = random.choice(first_names)
    for _ in first_names:
        lname = random.choice(surnames)

for i in medical_equipment:
        
        
        
        register = {
            "Name": f"{i}",
            "I.D.": random.randint(100000, 999999),
            "Status": random.choice(["On stock", "Off stock"])
        }
    
        new_patients.append(register)

file_name = 'Equipment.json'
data_list = []

if os.path.exists(file_name) and os.path.getsize(file_name) > 0:
    with open(file_name, 'r', encoding="utf-8") as file:
        try:
            data_list = json.load(file)
        except json.JSONDecodeError:
            print("Warning: JSON was corrupted. Starting fresh.")
            data_list = []


data_list.extend(new_patients)


with open(file_name, 'w', encoding="utf-8") as file:
    json.dump(data_list, file, indent=4)