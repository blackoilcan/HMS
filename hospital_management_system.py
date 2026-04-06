class Patient:
    def __init__(self, pid, name, age, gender):
        self.pid = pid
        self.name = name
        self.age = age
        self.gender = gender
        self.history = []
        self.bill = 0


class Doctor:
    def __init__(self, did, name, specialization):
        self.did = did
        self.name = name
        self.specialization = specialization


class Hospital:
    def __init__(self):
        self.patients = {}
        self.doctors = {}
        self.appointments = []

    def register_patient(self):
        pid = input("Enter Patient ID: ")
        name = input("Enter Name: ")
        age = input("Enter Age: ")
        gender = input("Enter Gender: ")

        self.patients[pid] = Patient(pid, name, age, gender)
        print("Patient Registered Successfully!\n")

    def add_doctor(self):
        did = input("Enter Doctor ID: ")
        name = input("Enter Doctor Name: ")
        specialization = input("Enter Specialization: ")

        self.doctors[did] = Doctor(did, name, specialization)
        print("Doctor Added Successfully!\n")

    def schedule_appointment(self):
        pid = input("Enter Patient ID: ")
        did = input("Enter Doctor ID: ")
        date = input("Enter Appointment Date: ")

        if pid in self.patients and did in self.doctors:
            self.appointments.append((pid, did, date))
            print("Appointment Scheduled Successfully!\n")
        else:
            print("Invalid Patient or Doctor ID\n")

    def add_medical_history(self):
        pid = input("Enter Patient ID: ")

        if pid in self.patients:
            record = input("Enter Medical Record: ")
            self.patients[pid].history.append(record)
            print("Medical History Added!\n")
        else:
            print("Patient Not Found\n")

    def generate_bill(self):
        pid = input("Enter Patient ID: ")

        if pid in self.patients:
            amount = float(input("Enter Amount: "))
            self.patients[pid].bill += amount
            print("Bill Updated Successfully!\n")
        else:
            print("Patient Not Found\n")

    def view_patient(self):
        pid = input("Enter Patient ID: ")

        if pid in self.patients:
            p = self.patients[pid]
            print("\n----- Patient Details -----")
            print("ID:", p.pid)
            print("Name:", p.name)
            print("Age:", p.age)
            print("Gender:", p.gender)
            print("Medical History:", p.history)
            print("Total Bill:", p.bill)
            print("----------------------------\n")
        else:
            print("Patient Not Found\n")


hospital = Hospital()

while True:
    print("===== HOSPITAL MANAGEMENT SYSTEM =====")
    print("1. Register Patient")
    print("2. Add Doctor")
    print("3. Schedule Appointment")
    print("4. Add Medical History")
    print("5. Generate Bill")
    print("6. View Patient Details")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        hospital.register_patient()
    elif choice == '2':
        hospital.add_doctor()
    elif choice == '3':
        hospital.schedule_appointment()
    elif choice == '4':
        hospital.add_medical_history()
    elif choice == '5':
        hospital.generate_bill()
    elif choice == '6':
        hospital.view_patient()
    elif choice == '7':
        print("Exiting Program...")
        break
    else:
        print("Invalid Choice\n")
