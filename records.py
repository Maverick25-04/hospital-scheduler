from basics import (doctors, patients, appointments, read_text, read_number,
                    find_doctor, find_patient, print_appointment_list)

patient_count = 0

def add_doctor():
    print("\n--- Add Doctor ---")
    doctor_id = read_text("Doctor ID: ").upper()
    if find_doctor(doctor_id) is not None:
        print("  A doctor with this ID already exists.")
        return
    name = read_text("Doctor name: ")
    spec = read_text("Specialization: ").title()
    fee = read_number("Consultation fee (Rs.): ", 1, 100000)
    doctors.append({"id": doctor_id, "name": name, "specialization": spec, "fee": fee})
    print(f"  Doctor {name} ({spec}), fee Rs. {fee}, added with ID {doctor_id}.")

def add_patient():
    global patient_count
    print("\n--- Add Patient ---")
    name = read_text("Patient name: ")
    age = read_number("Age: ", 0, 120)
    print("  Gender: 1. Male  2. Female  3. Other")
    gender = ["Male", "Female", "Other"][read_number("  Choose gender: ", 1, 3) - 1]
    while True:
        contact = read_text("Contact number (10 digits): ")
        if contact.isdigit() and len(contact) == 10:
            break
        print("  Enter exactly 10 digits.")
    patient_count += 1
    patient_id = f"P{patient_count:03d}"
    patients.append({"id": patient_id, "name": name, "age": age, "gender": gender,
                     "contact": contact})
    print(f"  Patient registered. Patient ID: {patient_id}")


def show_doctors():
    print("\n--- Doctors by Specialization ---")
    if len(doctors) == 0:
        print("  No doctors added yet.")
        return
    # collect the distinct specializations
    specs = []
    for d in doctors:
        if d["specialization"] not in specs:
            specs.append(d["specialization"])
    specs.sort()
    for s in specs:
        print(f"\n  {s}")
        for d in doctors:
            if d["specialization"] == s:
                print(f"    {d['id']:<8} Dr. {d['name']:<15} Fee: Rs. {d['fee']}")


def show_patients():
    print("\n--- Patients ---")
    if len(patients) == 0:
        print("  No patients registered yet.")
        return
    for p in patients:
        print(f"  {p['id']}  {p['name']:<15} Age: {p['age']:<3} Gender: {p['gender']:<7} Contact: {p['contact']}")

def search_appointments():
    print("\n--- Search Appointments ---")
    print("  1. By patient name")
    print("  2. By doctor name")
    choice = read_number("  Choose: ", 1, 2)
    term = read_text("Enter name (full or partial): ").lower()

    results = []
    for a in appointments:
        if a["status"] != "Booked":
            continue
        if choice == 1:
            name = find_patient(a["patient_id"])["name"]
        else:
            name = find_doctor(a["doctor_id"])["name"]
        if term in name.lower():
            results.append(a)
    print()
    print_appointment_list(results)
